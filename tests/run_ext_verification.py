import sys, json
sys.path.insert(0,'src')
from fractions import Fraction
from rcd_ext import *
from rcd_feedback import run_reduced_pair, run_adaptive_pair, H_frac, S_values
from rcd_persistent import benchmark as persistent_benchmark

checks=[]
def ck(name, ok, detail=""):
    checks.append({'check':name,'pass':bool(ok),'detail':str(detail),'classification':'Independently reproduced computation' if ok else 'Unresolved'})
    print(('PASS' if ok else 'FAIL'), name, detail)

# Sec 13 census (cached result file if present, else recompute small? recompute full - ~1.4s)
r=expansion_census(10000)
ck('Sec13 expansion census', r['period3_recurrences']==10000 and r['max_transient']==260 and r['max_transient_k']==6171 and r['same_traj_as_baseline']==[1], r)

# Sec 10 RF
pats=rf_patterns(5,3)
ck('Sec10 RF n=5 k=3', sum(pats.values())==21 and pats=={(5,0,0):3,(4,1,0):6,(3,2,0):6,(3,1,1):3,(2,2,1):3}, pats)

# Sec 15
ck('Sec15 7/14 -> 22/7', odd_multiplier_rule(7)==(22,7))
ck('Sec15 odd rule general', all(odd_multiplier_rule(k)==(3*k+1,k) for k in range(1,200,2)))

# Sec 14 temporal offsets: quotient cycles for m=1,2,3 once in cycle
def quotient_cycle(m, k=1, t_start=None):
    # states T^t(k) and T^t(2^m k); quotient for t>=m over one period-3 window in cycle
    # use large t to be in cycle: t0 = entry of k + m + 3
    seqk=[k]; seqd=[(2**m)*k]
    for _ in range(600):
        seqk.append(T_pos(seqk[-1])); seqd.append(T_pos(seqd[-1]))
    return [Fraction(seqk[t], seqd[t]) for t in range(300,303)]
for m, exp in [(3,[Fraction(1)]*3),(1,[Fraction(4),Fraction(1,2),Fraction(1,2)]),(2,[Fraction(2),Fraction(2),Fraction(1,4)])]:
    qc=quotient_cycle(m)
    rots=[exp[i:]+exp[:i] for i in range(3)]
    ck(f'Sec14 offset m={m} quotient cycle (up to rotation)', qc in rots, qc)
    ck(f'Sec14 offset m={m} product=1', qc[0]*qc[1]*qc[2]==1)

# Sec 29/30
cyc=G_cycle()
ck('Sec29 G cycle states', cyc==[(3,5),(10,16),(5,8),(16,24),(8,12),(4,6),(2,3),(6,10)], cyc)
ck('Sec29 G norms', [phi_norm(p) for p in cyc]==[-1,4,1,64,16,4,1,-4])
seq=cyc+[cyc[0]]
ck('Sec29 G displacement norms', [phi_norm((seq[i+1][0]-seq[i][0],seq[i+1][1]-seq[i][1])) for i in range(8)]==[5,1,41,16,4,1,-5,-1])
ck('Sec30 K events', coupling_K((5,8))==(0,20) and coupling_K((2,3))==(5,0) and all(coupling_K(p)==(0,0) for p in cyc if p not in [(5,8),(2,3)]))
ck('Sec30 K_total norm -275', phi_norm((5,20))==-275)
ck('Sec29 H conjugacy [-30,30]^2', all(H_system(L_map((a,b)))==L_map(G((a,b))) for a in range(-30,31) for b in range(-30,31)))
# phi^5, phi^6 in cycle: phi^5=(5,3)? compute powers: phi^n as pair via multiplication by (0,1)
def phi_pow(n):
    r=(1,0)
    for _ in range(n): r=phi_mul(r,(0,1))
    return r
ck('Sec29 phi^5 and phi^6 occur', phi_pow(5) in cyc and phi_pow(6) in cyc, (phi_pow(5),phi_pow(6)))

# Sec 31: G_c mixed parity factor 2c-1 — verify K formula for general c on nonnegative coords
def Gc(p,c):
    a,b=p
    if a%2==0 and b%2==0: return (a//2,b//2)
    return (c*a+(a%2), c*b+(b%2))
def Tc(x,c): return x//2 if x%2==0 else c*x+1
ok=True; ok2=True
for c in [1,3,5,7,9]:
    for a in range(0,40):
        for b in range(0,40):
            J=(Tc(a,c), Tc(b,c))
            g=Gc((a,b),c); K=(g[0]-J[0], g[1]-J[1])
            if a%2==b%2:
                if K!=(0,0): ok=False
            elif a%2==0 and b%2==1:
                if K!=(Fraction(a*(2*c-1),2), 0) and K[0]*2!=a*(2*c-1): ok2=False
                if K[1]!=0: ok2=False
            elif a%2==1 and b%2==0:
                if K[1]*2!=b*(2*c-1) or K[0]!=0: ok2=False
ck('Sec31 G_c same-parity K=0 (J = per-coordinate T_c)', ok)
ck('Sec31 G_c mixed-parity K contains factor 2c-1', ok2)

# Sec 32
ck('Sec32 I = Eisenstein norm of (A-C,B-C)', all(eisenstein_norm(A-C,B-C)==A*A+B*B+C*C-A*B-B*C-C*A for A in range(0,20) for B in range(0,20) for C in range(0,20)))
ck('Sec32 N_E - N_G = 2v^2', all(eisenstein_norm(u,v)-golden_form(u,v)==2*v*v for u in range(-10,11) for v in range(-10,11)))

# Sec 33 Fibonacci matrix
ck('Sec33 M^n = [[F(n+1),F(n)],[F(n),F(n-1)]]', all(mat_pow(FIB_MATRIX,n)==((fib(n+1),fib(n)),(fib(n),fib(n-1))) for n in range(1,25)))

# Sec 34 prime displacement cancellation identity
ok=True
for p in [2,3,5,7]:
    for q in [2,3,5,7]:
        for n in [1,3,5,7,9,15]:
            for t in [1,2,3,5]:
                if prime_ratio(p,q*n,t)*prime_ratio(q,n,t) != prime_ratio(q,p*n,t)*prime_ratio(p,n,t): ok=False
ck('Sec34 C_p(qn,t)C_q(n,t)=C_q(pn,t)C_p(n,t)', ok)
ck('Sec34 T^t(2n)=T^(t-1)(n) for t>=1', all(T_pow(2*n,t)==T_pow(n,t-1) for n in range(1,100) for t in range(1,10)))

# Sec 21 decomposition discrepancy: R=0 iff a in {-1,0,1} under mirrored dynamics
def R_val(a,b):
    return Fraction(4*a-T_any(a), T_any(b)) if T_any(b)!=0 else None
ck('Sec21 R(a,b)=0 iff a in {-1,0,1} (b=3)', all((R_val(a,3)==0)==(a in (-1,0,1)) for a in range(-50,51)))
ck('Sec21 even a: 4a-T(a)=7a/2; odd a: =a-1 (positive)', all(4*a-T_pos(a)==Fraction(7*a,2) if a%2==0 else 4*a-T_pos(a)==a-1 for a in range(1,100)))

# Sec 27 phase identities
ck('Sec27 (X-Y)^2+(Y-Z)^2+(Z-X)^2=14I', all((lambda X,Y,Z: (X-Y)**2+(Y-Z)**2+(Z-X)**2==14*(A*A+B*B+C*C-A*B-B*C-C*A))(A+4*B+2*C,4*A+2*B+C,2*A+B+4*C) for A in range(15) for B in range(15) for C in range(15)))

# Identity-recovery (post-spec observable)
pair=(7,14); chain=[pair]
for _ in range(6):
    pair=H_raw(pair); chain.append(pair)
ck('Identity-recovery chain 7/14', [Fraction(a,b) for a,b in chain]==[Fraction(1,2),Fraction(22,7),Fraction(1,2),Fraction(34,11),Fraction(1,2),Fraction(52,17),Fraction(1,2)], chain)
ck('Identity recoveries at clicks 0,2,4,6', [t for t,p in enumerate(chain) if Fraction(*p)==Fraction(1,2)]==[0,2,4,6])

json.dump(checks, open('results/ext_verification.json','w'), indent=1)
print(f"\n{sum(c['pass'] for c in checks)}/{len(checks)} passed")
sys.exit(0 if all(c['pass'] for c in checks) else 1)
