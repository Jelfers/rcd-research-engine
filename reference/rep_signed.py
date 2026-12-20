from itertools import product
from collections import Counter
from fractions import Fraction as F

def T(n):
 if n<0:return -T(-n)
 return n//2 if n%2==0 else 3*n+1

def orbit(a, coupled=False):
 seen={}; hist=[]
 for t in range(300):
  if a in seen:return hist[seen[a]:]
  seen[a]=t;hist.append(a)
  if coupled:a=(T(a[0]),T(a[0]+a[1]),T(a[2]))
  else:a=tuple(map(T,a))
 return None
for den in (1,2,3):
 for target in (0,5,7,14):
  for signed in (False,True):
   lo=-10 if signed else 0; hi=10
   seeds=[(a,b,target*den-a-b) for a,b in product(range(lo,hi+1),repeat=2) if lo<=target*den-a-b<=hi]
   for coupled in (False,True):
    counts=Counter(); cycles=set(); periods=Counter()
    for a in seeds:
     c=orbit(a,coupled)
     if c is None:counts['unresolved']+=1;continue
     s=tuple(sum(x) for x in c); periods[len(c)]+=1
     cycles.add(min(s[i:]+s[:i] for i in range(len(s))))
     counts['constant zero' if all(x==0 for x in s) else 'balanced active' if sum(s)==0 else 'nonzero mean']+=1
    print(den,target,signed,coupled,len(seeds),dict(counts),dict(periods),len(cycles))
