from fractions import Fraction as F
from collections import Counter
from itertools import product

def T(n):
 s=-1 if n<0 else 1;n=abs(n);return s*(n//2 if n%2==0 else 3*n+1)
# persistent two slots per group; feedback transfers copies of first group's constituents into second, retaining ancestry via signed multiplicities.
# fixed basis of unreduced fractions, coefficients evolve by addition/subtraction, atoms evolve independently.
seeds=[(a,b) for a in range(-5,6) for b in range(1,4)]
for op in ['off','add','sub']:
 counts=Counter(); examples={}
 for (a,b),(c,d) in product(seeds,repeat=2):
  state=(1,b,1,d,a,c,0) # atom numerators, denominators, A coefficient, B own coefficient, B transferred coefficient
  seen={}
  for t in range(301):
   if state in seen:
    p=t-seen[state];counts[p]+=1;examples.setdefault(p,((a,b),(c,d),state));break
   seen[state]=t
   x,y,z,w,A,B,C=state
   if op=='add': C+=A
   if op=='sub': B=-B;C=A-C
   state=(T(x),T(y),T(z),T(w),A,B,C)
  else:counts['limit']+=1
 print(op,counts,examples)
# exact example numeric trajectory for 1/2 and -1/3, subtraction
x,y,z,w,A,B,C=1,2,1,3,1,-1,0
for t in range(10):
 print(t,(x,y,z,w,A,B,C),F(A*x,y),F(B*z,w)+F(C*x,y))
 B=-B;C=A-C;x,y,z,w=map(T,(x,y,z,w))
