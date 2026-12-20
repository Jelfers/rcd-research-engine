from collections import Counter
from itertools import product
from fractions import Fraction
from math import comb

def T(x):return x//2 if x%2==0 else 3*x+1
def orbit(x):
 s={}; p=[]
 while x not in s:
  s[x]=len(p);p.append(x);x=T(x)
 return p,s[x]
def canon(t):return min(t[i:]+t[:i] for i in range(len(t)))
def run(n):
 O={x:orbit(x) for x in range(n+1)}; K=max(e for p,e in O.values()); vals={x:tuple(p[e+(K+j-e)%(len(p)-e)] for j in range(3)) for x,(p,e) in O.items()}; C=Counter(); first=Counter(); bal=[]; vol=Counter()
 for a in range(n+1):
  for b in range(n-a+1):
   r=(a,b,n-a-b); z=tuple(sum(vals[x][j] for x in r) for j in range(3)); C[canon(z)]+=1; first[sum(map(T,r))]+=1;vol[sum(z)]+=1
   if len(set(z))==1:bal.append(r)
 assert sum(C.values())==comb(n+2,2)
 print(n,K,dict(sorted(C.items())), 'first',dict(sorted(first.items())), 'balanced',bal,'volume',dict(vol))
 return C
for n in [2,5,7,14,21]:run(n)
# recursive volume graph
for n in [2,7,14,21]:
 print('graph',n, {7*m:comb(3,m)*comb(n-1,m-1) for m in range(1,min(3,n)+1)})
# actual phase minima and equilibrium examples
for n in range(1,15):
 p,e=orbit(n); print(n,p[e+(-e)%(len(p)-e)])
