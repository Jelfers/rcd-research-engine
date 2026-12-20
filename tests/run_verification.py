import sys, json
sys.path.insert(0,'src')
from fractions import Fraction
from math import gcd
from rcd_core import *

checks=[]
def ck(name, ok, detail=""):
    checks.append({'check':name,'pass':bool(ok),'detail':str(detail)})
    print(('PASS' if ok else 'FAIL'), name, detail)

# Sec 10 exact restrictions, test odd n up to 10001
ok=True
for n in range(1,10002,2):
    if gcd(n,2*n+1)!=1 or gcd(n,3*n+1)!=1 or gcd(2*n+1,3*n+1)!=1: ok=False
ck('Sec10 gcd identities odd n<=10001', ok)
# even: D=-T and FF(D)==FF(T) absolute
ok=all( ( (n//2 if n%2==0 else None) is not None) for n in [2])
for n in range(2,2000,2):
    D=-n//2; T=n//2
    if D!=-T or factor_family(D)!=factor_family(T): ok=False
ck('Sec10 even D=-T, FF equal', ok)

# Sec 12 completed loop
seq=[4,2,1,4]
led=displacement_ledger(seq)
ck('Sec12 loop displacements', [s['displacement'] for s in led['steps']]==[-2,-1,3], led)
ck('Sec12 loop totals', led['D_positive']==3 and led['D_negative']==-3 and led['D_absolute']==6 and led['D_net']==0)
fd=factor_displacement_ledger(seq)
ck('Sec12 loop factor net zero all p', all(v['net']==0 for v in fd.values()), fd)

# Sec 3 mirrored reflection T_-(-n) = -T(n)
ok=True
for n in range(1,500):
    if T_mirrored(-n) != -T_positive(n): ok=False
ck('Sec3 mirrored reflection', ok)
# mirrored trajectory -9..-1 enter -4/-2/-1
res={}
for n in range(-9,0):
    seq,e=trajectory(n, T_mirrored, {-4,-2,-1})
    res[n]={'seq':seq,'entry':e}
    if e is None: ok=False
ck('Sec3 mirrored -9..-1 all enter terminal', ok)
json.dump(res, open('results/stage2_mirrored.json','w'), default=str, indent=1)

# half scaled
T_half=make_T_half_scaled()
seq,e=trajectory(Fraction(-9,2), T_half, {Fraction(-2),Fraction(-1),Fraction(-1,2)})
ck('Sec3 half-scaled terminal loop reachable example', e is not None, seq)
# verify loop itself
ck('Sec3 half-scaled loop', T_half(Fraction(-2))==Fraction(-1) and T_half(Fraction(-1))==Fraction(-1,2) and T_half(Fraction(-1,2))==Fraction(-2))

# Sec 23 collective cycles
cyc=result_cycles()
exp={'add':[[2,8,4],[3,5,6]],'sub':[[-3,2,1],[-2,-1,3],[0,0,0]],'mul':[[1,16,4],[2,4,8]]}
for k in exp: ck(f'Sec23 {k} cycles', sorted(cyc[k])==sorted(exp[k]), cyc[k])
ck('Sec23 div cycles', [list(map(str,c)) for c in cyc['div']]==[['1/4','2','2'],['1/2','1/2','4'],['1','1','1']], cyc['div'])
# invariants over 3 observations
ck('Sec23 sum add cycle =14 each', all(sum(c)==14 for c in cyc['add']))
ck('Sec23 sum sub cycle =0 each', all(sum(c)==0 for c in cyc['sub']))
import math
ck('Sec23 prod mul =64 each', all(math.prod(c)==64 for c in cyc['mul']))
ck('Sec23 prod div =1 each', all(math.prod(c)==1 for c in cyc['div']))

# Sec 23 new-family occurrence under balanced phases: enumerate 9 phase pairs, results at t=0..? 
# Definition in spec: presence in result absent from union of current operand families.
# Evaluate over the 9 ordered terminal operand pairs over their 3 synchronized clicks (27 obs? spec says occurrence 7/9 etc)
# Compute per pair: does any? Let's compute fraction of (pair,click) observations = 27
vals=[1,4,2]
for opname, expected in [('add',Fraction(7,9)),('sub',Fraction(2,9)),('mul',Fraction(0)),('div',Fraction(0))]:
    total=0; hits=0
    for a in vals:
        for b in vals:
            x,y=a,b
            for t in range(3):
                v=OPS[opname](x,y)
                if v is not None:
                    total+=1
                    rf=factor_family(v.numerator) | factor_family(v.denominator) if isinstance(v,Fraction) else factor_family(v)
                    uf=factor_family(x)|factor_family(y)
                    if rf-uf: hits+=1
                x=T_positive(x); y=T_positive(y)
    ck(f'Sec23 new-family {opname}', Fraction(hits,total)==expected, f'{hits}/{total}')

# Sec 15 example
r=relational_displacement(5,2,'add')
ck('Sec15 example R=5', r.get('R')==5, r)
# Sec 16 expression displacement identities for add/sub/mul/div on random pairs over clicks
import random
random.seed(1); ok=True
for _ in range(200):
    a=random.randint(1,200); b=random.randint(1,200)
    for opname in OPS:
        E0=OPS[opname](a,b); E1=OPS[opname](T_positive(a),T_positive(b))
        if E0 is None or E1 is None: continue
        DE=E1-E0
        Da=T_positive(a)-a; Db=T_positive(b)-b
        if opname=='add': f=Da+Db
        elif opname=='sub': f=Da-Db
        elif opname=='mul': f=a*Db+b*Da+Da*Db
        else:
            if b+Db==0: continue
            f=Fraction(b*Da-a*Db, b*(b+Db))
        if Fraction(DE)!=Fraction(f): ok=False
ck('Sec16 expression displacement identities (200 random pairs, all ops)', ok)

# Sec 14 example
ck('Sec14 5+2=7 FF', factor_family(5)=={5} and factor_family(2)=={2} and factor_family(7)=={7})

json.dump(checks, open('results/verification.json','w'), indent=1)
print(f"\n{sum(c['pass'] for c in checks)}/{len(checks)} passed")
sys.exit(0 if all(c['pass'] for c in checks) else 1)
