import numpy as np
N=100000
pmax=31
ps=[2,3,5,7,11,13,17,19,23,29,31]
x=np.arange(1,N*pmax+1,dtype=np.int64)
for k in range(21):
 if k in (0,1,2,3,5,10,20):
  print(k, [int(np.count_nonzero(x[p-1:N*p:p]!=p*x[:N])) for p in ps])
 if k==20: break
 x=np.where(x%2==0,x//2,3*x+1)
# exact sieve by index, with independent inclusion-exclusion check for first 6 primes
from itertools import combinations
n=np.arange(1,N+1,dtype=np.int64)
a=n.copy(); b=2*n.copy()
for k in range(7):
 if k in (0,1,2,3,6):
  for op,v in [('sub',2*a),('halfsub',2*a+b),('halfmul',-2*a*b)]: # scaled integer representations for half-domain expressions
   mask=np.ones(N,dtype=bool); total=0
   for j,p in enumerate(ps[:6]):
    mask &= n%p!=0
    total=sum((-1)**len(c)*int(v[np.prod(c,dtype=np.int64)-1::np.prod(c,dtype=np.int64)].sum()) for r in range(j+2) for c in combinations(ps[:j+1],r))
    assert total==int(v[mask].sum())
   print('sieve',k,op,mask.sum(),total)
 a=np.where(a%2==0,a//2,3*a+1);b=np.where(b%2==0,b//2,3*b+1)
