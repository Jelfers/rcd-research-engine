"""
RCD extension modules — Master Spec 2026-12-20 (sections referenced per function).
Exact arithmetic only: int / Fraction. No significance interpretation.
"""
from fractions import Fraction
from math import comb, gcd
from collections import Counter

def T_any(n):
    """Positive: standard. Negative: mirrored. Zero: fixed. (Sec 3)"""
    n=int(n)
    if n==0: return 0
    if n>0: return n//2 if n%2==0 else 3*n+1
    return n//2 if n%2==0 else 3*n-1  # mirrored for negatives (n odd -> 3n-1)

def T_pos(n):
    return n//2 if n%2==0 else 3*n+1

def T_mirror_int(n):
    return T_any(n)

def lcm(a,b): return a//gcd(a,b)*b

# ---- Sec 7/8: raw fraction pairs ----
def H_raw(pair):
    a,b = pair
    return (T_any(a), T_any(b))

def frac_arith_raw(p,q,op):
    a,b=p; c,d=q
    if op=='add': return (a*d+b*c, b*d)
    if op=='sub': return (a*d-b*c, b*d)
    if op=='mul': return (a*c, b*d)
    if op=='div':
        if c==0: return None
        return (a*d, b*c)
    raise ValueError(op)

def raw_trajectory(pair, steps):
    seq=[pair]
    for _ in range(steps):
        seq.append(H_raw(seq[-1]))
    return seq

def find_cycle(seq):
    seen={}
    for i,s in enumerate(seq):
        if s in seen: return seen[s], i-seen[s]
        seen[s]=i
    return None, None

# ---- Sec 10: Representation Families ----
def weak_compositions(n,k):
    if k==1:
        yield (n,); return
    for x in range(n+1):
        for rest in weak_compositions(n-x,k-1):
            yield (x,)+rest

def rf_patterns(n,k):
    pats={}
    for comp in weak_compositions(n,k):
        key=tuple(sorted(comp,reverse=True))
        pats[key]=pats.get(key,0)+1
    return pats

def grouped_unity(comp):
    return '-'.join('1'*x if x>0 else '0' for x in comp)

# ---- Sec 11: decomposition displacement ----
def decomposition_next(n, groups):
    O=sum(x for x in groups if x>0 and x%2==1); q=sum(1 for x in groups if x>0 and x%2==1)
    return Fraction(n,2)+Fraction(5*O,2)+q

def aggregation_defect(groups):
    return sum(T_pos(x) for x in groups) - T_pos(sum(groups))

# ---- Sec 12/13/14: expansion ----
def expansion_trajectory(a,b,steps):
    """raw pair (a,b) transformed independently without reduction; return list of pairs"""
    return raw_trajectory((a,b), steps)

def expansion_census(N=10000, max_steps=100000):
    """Sec 13: starting (k,2k) for k=1..N, raw independent transformation.
    Verified claims: all period-3 recurrences; terminal ordered cycle (1,2)->(4,1)->(2,4)->(1,2)
    up to rotation; only k=1 same complete synchronized numerical trajectory as baseline 1/2;
    max transient 260 at multiplier 6171."""
    terminal=[(1,2),(4,1),(2,4)]
    def is_terminal(p): return p in terminal
    baseline = expansion_trajectory(1,2,3)  # values trajectory of pairs
    base_values=[Fraction(a,b) for a,b in baseline]
    results={'N':N,'period3_recurrences':0,'all_terminal_cycle':True,'same_traj_as_baseline':[],
             'max_transient':-1,'max_transient_k':None,'failures':[]}
    for k in range(1,N+1):
        pair=(k,2*k); seq=[pair]; seen={pair:0}
        transient=None; period=None
        cur=pair
        for t in range(1,max_steps+1):
            cur=H_raw(cur); seq.append(cur)
            if cur in seen:
                transient=seen[cur]; period=t-seen[cur]; break
            seen[cur]=t
        if period!=3:
            results['failures'].append({'k':k,'period':period}); continue
        results['period3_recurrences']+=1
        cyc=seq[transient:transient+3]
        rots=[terminal[i:]+terminal[:i] for i in range(3)]
        if cyc not in rots: results['all_terminal_cycle']=False; results['failures'].append({'k':k,'cycle':cyc})
        if transient>results['max_transient']:
            results['max_transient']=transient; results['max_transient_k']=k
        # complete synchronized numerical trajectory equal to baseline 1/2 trajectory?
        vals=[Fraction(a,b) for a,b in seq[:4]]
        # baseline extended periodically: values of (1,2) trajectory repeat period 3
        base_ext=[Fraction(a,b) for a,b in expansion_trajectory(1,2,len(seq)-1)]
        if vals==base_ext[:len(vals)] and len(seq)>=4:
            # only count if full trajectory to cycle matches baseline at every click
            full=[Fraction(a,b) for a,b in seq]
            if full==base_ext: results['same_traj_as_baseline'].append(k)
    return results

# ---- Sec 15: 22/7 ----
def odd_multiplier_rule(k):
    """k/(2k) -> ((3k+1)/k) as raw pair after one transformation: (T(k), T(2k)) = (3k+1, k)"""
    return (T_pos(k), T_pos(2*k))

# ---- Sec 16: adaptive common-denominator step ----
def adaptive_step(a,b,op=None):
    """a,b Fractions. y = b if op None else a op b. Returns (next_a, next_b, u, y) or None if undefined."""
    a=Fraction(a); b=Fraction(b)
    if op is None: y=b
    elif op=='add': y=a+b
    elif op=='sub': y=a-b
    elif op=='mul': y=a*b
    elif op=='div':
        if b==0: return None
        y=a/b
    d=lcm(a.denominator, y.denominator); u=Fraction(1,d)
    ai=int(a/u); yi=int(y/u)
    return (u*T_any(ai), u*T_any(yi), u, y)

# ---- Sec 29/30: Z[phi] ----
def phi_norm(p): a,b=p; return a*a+a*b-b*b
def phi_mul(p,q): a,b=p; c,d=q; return (a*c+b*d, a*d+b*c+b*d)
def phi_conj(p): a,b=p; return (a+b,-b)
def phi_trace(p): a,b=p; return 2*a+b

def G(p):
    a,b=p
    if a%2==0 and b%2==0: return (a//2,b//2)
    return (3*a+(a%2), 3*b+(b%2))

def H_system(p):
    a,b=p
    if a%2==0 and b%2==0: return (a//2,b//2)
    rep={(1,0):(1,0),(0,1):(0,1),(1,1):(1,-1),(0,0):(0,0)}[(a%2,b%2)]
    return (3*a+rep[0], 3*b+rep[1])

def L_map(p): a,b=p; return (a,b-a)
def L_inv(p): a,b=p; return (a,b+a)

def G_cycle(start=(3,5), limit=100):
    seq=[start]; cur=start
    for _ in range(limit):
        cur=G(cur); 
        if cur==start: return seq
        seq.append(cur)
    return seq

def coupling_K(p):
    a,b=p
    J=(T_pos(a) if a>=0 else T_any(a), T_pos(b) if b>=0 else T_any(b))
    g=G(p)
    return (g[0]-J[0], g[1]-J[1])

# ---- Sec 31: general quadratic ----
def quad_norm(p,d): a,b=p; return a*a+a*b-d*b*b
def quad_mul(beta,p,d):
    u,v=beta; a,b=p
    return (u*a+d*v*b, v*a+(u+v)*b)

# ---- Sec 32 ----
def eisenstein_norm(u,v): return u*u-u*v+v*v
def golden_form(u,v): return u*u-u*v-v*v

# ---- Sec 33: matrices (exact integer 2x2) ----
def mat_mul(M,N): return ((M[0][0]*N[0][0]+M[0][1]*N[1][0], M[0][0]*N[0][1]+M[0][1]*N[1][1]),
                          (M[1][0]*N[0][0]+M[1][1]*N[1][0], M[1][0]*N[0][1]+M[1][1]*N[1][1]))
def mat_pow(M,n):
    R=((1,0),(0,1))
    while n: 
        if n&1: R=mat_mul(R,M)
        M=mat_mul(M,M); n>>=1
    return R
FIB_MATRIX=((1,1),(1,0))
def fib(n):
    if n==0: return 0
    return mat_pow(FIB_MATRIX,n)[0][1]

# ---- Sec 34: prime displacement ----
def T_pow(n,t):
    for _ in range(t): n=T_pos(n)
    return n
def prime_defect(p,n,t): return T_pow(p*n,t)-p*T_pow(n,t)
def prime_ratio(p,n,t): return Fraction(T_pow(p*n,t), p*T_pow(n,t))
