from collections import Counter
from fractions import Fraction

def T(n):
    if n<0:return -T(-n)
    return n//2 if n%2==0 else 3*n+1

def orbit(s,cap=10000):
    seen={}; path=[]
    for t in range(cap+1):
        if s in seen:return seen[s],path[seen[s]:],path
        seen[s]=t;path.append(s);s=tuple(map(T,s))
    raise RuntimeError('unresolved')
if __name__=='__main__':
    counts=Counter(); longest=(-1,0); same=0
    for k in range(1,10001):
        e,c,p=orbit((k,2*k));counts[len(c)]+=1;longest=max(longest,(e,k))
        assert all(p[t][1]==p[t-1][0] for t in range(1,len(p)))
        assert set(c)=={(1,2),(4,1),(2,4)}
        same+=all(Fraction(a,b)==[Fraction(1,2),Fraction(4),Fraction(1,2)][t%3] for t,(a,b) in enumerate(p)) and all(Fraction(*c[j])==[Fraction(1,2),Fraction(4),Fraction(1,2)][(e+j)%3] for j in range(3))
    print('period counts',counts,'longest entry and seed',longest,'same numerical trajectory',same)
