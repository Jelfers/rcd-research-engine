"""
RCD Research Engine core — exact arithmetic only (int / Fraction).
Implements spec sections 3-23. No interpretation of significance.
"""
from fractions import Fraction
from math import gcd, log
from collections import defaultdict
import json

# ---------- factorization ----------
def spf_sieve(n):
    spf = list(range(n+1))
    for i in range(2, int(n**0.5)+1):
        if spf[i]==i:
            for j in range(i*i, n+1, i):
                if spf[j]==j: spf[j]=i
    return spf

def factorize(n, spf=None):
    """return dict p->exp for |n|, n!=0"""
    n = abs(int(n))
    if n == 0: raise ValueError("zero has no prime factors")
    if n == 1: return {}
    out={}
    if spf and n < len(spf):
        while n>1:
            p=spf[n]; c=0
            while n%p==0: n//=p; c+=1
            out[p]=c
        return out
    d=2
    while d*d<=n:
        while n%d==0: out[d]=out.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: out[n]=out.get(n,0)+1
    return out

def factor_family(n):
    if n==0: return set()
    return set(factorize(n).keys())

def vp_rational(fr, p):
    fr = Fraction(fr)
    if fr==0: raise ValueError("zero")
    def vp_int(x):
        x=abs(x); c=0
        while x%p==0 and x!=0: x//=p; c+=1
        return c
    return vp_int(fr.numerator)-vp_int(fr.denominator)

# ---------- Collatz configurations (Sec 3) ----------
def T_positive(n):
    return n//2 if n%2==0 else 3*n+1

def T_mirrored(n):  # defined for negative n, 3n-1 on odd
    return n//2 if n%2==0 else 3*n-1

def T_signed(n):  # ordinary 3n+1 even for negative odd
    return n//2 if n%2==0 else 3*n+1

def make_T_half_scaled(u=Fraction(1,2)):
    # n is Fraction multiple of u; m=n/u integer coordinate
    def T(n):
        n=Fraction(n); m=n/u
        assert m.denominator==1, "n not on u lattice"
        return n/2 if m.numerator%2==0 else 3*n-u
    return T

TERMINAL = {
    'positive': (4,2,1),
    'mirrored': (-4,-2,-1),
    'half_scaled': (Fraction(-2), Fraction(-1), Fraction(-1,2)),
}
ANCHOR = {'positive':4, 'mirrored':-4, 'half_scaled':Fraction(-2)}

def trajectory(n, T, terminal_set, max_steps=100000):
    """return list starting at n, ending with first terminal-set entry (included), plus entry index or None"""
    seq=[n]; seen={n:0}
    cur=n
    if cur in terminal_set:
        return seq, 0
    for i in range(1, max_steps+1):
        cur=T(cur); seq.append(cur)
        if cur in terminal_set:
            return seq, i
        if cur in seen:
            return seq, None  # cycle other than terminal
        seen[cur]=i
    return seq, None

# ---------- displacement ledgers (Sec 9,11) ----------
def displacement_ledger(seq):
    steps=[]
    Dpos=Dneg=Dabs=Dnet=0
    for a,b in zip(seq, seq[1:]):
        d=b-a
        steps.append({'origin':a,'displacement':d,'destination':b,
                      'origin_ff':sorted(factor_family(a)) if a!=0 else [],
                      'disp_ff':sorted(factor_family(d)) if d!=0 else [],
                      'dest_ff':sorted(factor_family(b)) if b!=0 else []})
        if d>0: Dpos+=d
        elif d<0: Dneg+=d
        Dabs+=abs(d); Dnet+=d
    assert Dnet == (seq[-1]-seq[0] if seq else 0), "net displacement identity failed"
    return {'steps':steps,'D_positive':Dpos,'D_negative':Dneg,'D_absolute':Dabs,'D_net':Dnet}

def factor_displacement_ledger(seq):
    primes=set()
    facs=[]
    for x in seq:
        f=factorize(x) if x!=0 else {}
        facs.append(f); primes.update(f.keys())
    per={}
    for p in sorted(primes):
        deltas=[]; pos=neg=absum=0
        for f0,f1 in zip(facs, facs[1:]):
            d=f1.get(p,0)-f0.get(p,0); deltas.append(d)
            if d>0: pos+=d
            elif d<0: neg+=d
            absum+=abs(d)
        net=sum(deltas)
        assert net == facs[-1].get(p,0)-facs[0].get(p,0)
        per[p]={'deltas':deltas,'positive':pos,'negative':neg,'absolute':absum,'net':net}
    return per

# ---------- factor family occupancy (Sec 7) ----------
def classify(Ft, F0):
    if not Ft and not F0: return 'unity_or_zero_check'
    if Ft==F0 and Ft: return 'exact_original'
    if Ft and Ft < F0: return 'proper_subset'
    if Ft and F0 and (Ft & F0) and not Ft<=F0: return 'mixed'
    if Ft and F0 and not (Ft & F0): return 'entirely_foreign'
    return 'unity'  # Ft empty, value +-1

def occupancy(seq):
    if seq[0]==0: return {'category':'zero'}
    F0=factor_family(seq[0])
    recs=[]; first_dep=None; complete_dep=None; first_ret=None; returns=0; in_orig=True
    last_occ={}
    for t,x in enumerate(seq):
        Ft=factor_family(x) if x!=0 else set()
        cat='zero' if x==0 else ('unity' if not Ft else classify(Ft,F0))
        recs.append({'t':t,'value':x,'ff':sorted(Ft),'class':cat})
        for p in Ft: last_occ[p]=t
        if cat!='exact_original' and first_dep is None and t>0: first_dep=t
        if F0 and not (Ft & F0) and complete_dep is None and t>0: complete_dep=t
        if t>0:
            if cat=='exact_original' and not in_orig:
                returns+=1
                if first_ret is None: first_ret=t
            in_orig = (cat=='exact_original')
    return {'F0':sorted(F0),'records':recs,'first_departure':first_dep,'complete_departure':complete_dep,
            'first_return':first_ret,'returns':returns,'last_occurrence':last_occ}

# ---------- phase populations (Sec 19) ----------
CYCLE=(1,4,2)  # c=(1,4,2) per spec
POS={1:0,4:1,2:2}
def phase_of(n):
    """trajectory to terminal; entry e, entry value, phase q=(j-e) mod3 where j=POS[entry]"""
    seq, e = trajectory(n, T_positive, {1,2,4})
    if e is None: return None
    entry=seq[e]; j=POS[entry]
    q=(j-e)%3
    return {'n':n,'entry_click':e,'entry_value':entry,'phase_q':q,'tau':e}

def phase_populations(N):
    counts=[0,0,0]
    details=[]
    for n in range(1,N+1):
        r=phase_of(n); counts[r['phase_q']]+=1; details.append(r)
    A,B,C=counts
    P0=A*A+B*B+C*C; P1=A*B+B*C+C*A
    I=P0-P1
    assert P0+2*P1==N*N
    assert I*2==(A-B)**2+(B-C)**2+(C-A)**2
    return {'N':N,'A':A,'B':B,'C':C,'P0':P0,'P1':P1,'P2':P1,'I':I,'I_percent':100*I/(N*N)}

# ---------- expression matrices (Sec 13-17) ----------
OPS={'add':lambda a,b: a+b,'sub':lambda a,b: a-b,'mul':lambda a,b: a*b,
     'div':lambda a,b: Fraction(a,b) if b!=0 else None}
def eval_matrix(pop, clicks=0):
    out=[]
    for a in pop:
        for b in pop:
            at=a; bt=b
            for _ in range(clicks):
                at=T_positive(at); bt=T_positive(bt)
            for name,op in OPS.items():
                v=op(at,bt)
                out.append({'a':a,'b':b,'a_t':at,'b_t':bt,'op':name,'result':v})
    return out

def relational_displacement(a,b,op_name):
    op=OPS[op_name]
    ab=op(a,b)
    if ab is None or not isinstance(ab,int): return None
    # T(ab) requires ab in positive domain per spec; mark unavailable otherwise
    if ab<=0: return {'available':False,'reason':'result outside positive domain'}
    lhs=T_positive(ab); rhs=op(T_positive(a),T_positive(b))
    if rhs is None: return {'available':False}
    return {'available':True,'R':lhs-rhs,'lhs':lhs,'rhs':rhs}

# ---------- collective loop verification (Sec 23) ----------
def result_cycles():
    # operands in terminal cycle, all 9 ordered pairs, synchronized 3 clicks
    vals=[1,4,2]
    cycles={}
    for name,op in OPS.items():
        seen={}
        for a in vals:
            for b in vals:
                seq=[]
                for t in range(3):
                    aa=vals[(POS[a]+t)%3] if False else None
                # evolve a,b independently from their starting values
                x,y=a,b; cyc=[]
                for t in range(3):
                    v=op(x,y); cyc.append(v)
                    x=T_positive(x); y=T_positive(y)
                key=tuple(cyc)
                # canonical rotation
                rots=[tuple(cyc[i:]+cyc[:i]) for i in range(3)]
                can=min(rots)
                seen[can]=seen.get(can,0)+1
        cycles[name]=sorted([list(k) for k in seen.keys()])
    return cycles

if __name__=='__main__':
    print(json.dumps(phase_populations(9)))
    print(result_cycles())
