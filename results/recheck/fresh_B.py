# Fresh independent re-implementation of the expansion census (Section B).
from fractions import Fraction
def T(n): return n//2 if n%2==0 else 3*n+1
def step(p): return (T(p[0]), T(p[1]))
terminal={(1,2),(4,1),(2,4)}
def traj(pair, cap=100000):
    seen={}; seq=[]; cur=pair
    while cur not in seen and len(seq)<cap:
        seen[cur]=len(seq); seq.append(cur); cur=step(cur)
    if cur not in seen: return None
    return seq, seen[cur], len(seq)-seen[cur]
base,_bt,_bp = traj((1,2))
base_vals=[Fraction(a,b) for a,b in base]
period3=0; maxt=(-1,None); baseline_equal=[]
for k in range(1,10001):
    r=traj((k,2*k))
    assert r is not None, k
    seq,tr,per=r
    cyc=set(seq[tr:])
    if per==3 and cyc==terminal: period3+=1
    if tr>maxt[0]: maxt=(tr,k)
    vals=[Fraction(a,b) for a,b in seq]
    if vals==base_vals[:len(vals)] and len(vals)<=len(base_vals): baseline_equal.append(k)
print('period3:',period3,'max_transient:',maxt,'baseline_equal:',baseline_equal)
