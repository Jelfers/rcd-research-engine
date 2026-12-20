from collections import Counter
from functools import lru_cache
from math import gcd
import json
@lru_cache(None)
def ff(n):
 n=abs(n); out=set(); p=2
 while p*p<=n:
  if n%p==0:
   out.add(p)
   while n%p==0:n//=p
  p+=1 if p==2 else 2
 if n>1:out.add(n)
 return frozenset(out)
def T(n):return n//2 if n%2==0 else 3*n+1
def path(n):
 a=[]
 while n not in (1,2,4):a.append(n);n=T(n)
 return a,n
@lru_cache(None)
def results(x,y):
 a,b=ff(x),ff(y); u=a|b; g=gcd(x,y)
 vals=[x+y,abs(x-y),x*y,None]; fs=[ff(vals[0]),ff(vals[1]),u,ff(x//g)|ff(y//g)]
 return tuple((bool(f-u),bool(f&u),v==0 if v is not None else False, v==1 if v is not None else x==y) for f,v in zip(fs,vals))
def run(N):
 paths=[path(n) for n in range(1,N+1)]; K=max(len(a) for a,b in paths); rows=[]
 for a,b in paths:
  r=a[:];n=b
  while len(r)<K+3:r.append(n);n=T(n)
  rows.append(r)
 phase=Counter(r[K] for r in rows); counts={s:[[0]*5 for _ in range(4)] for s in ['standard','pre','mixed','loop']}
 for i,x in enumerate(rows):
  for j,y in enumerate(rows):
   lo,hi=sorted((len(paths[i][0]),len(paths[j][0])))
   for t in range(hi+3):
    stages=['loop' if t>=hi else 'pre']
    if t==0:stages.append('standard')
    if lo<=t<hi:stages.append('mixed')
    for s in stages:
     for c,r in zip(counts[s],results(x[t],y[t])):
      c[0]+=1
      for k,v in enumerate(r,1):c[k]+=v
 print(json.dumps(dict(N=N,phase=phase,counts=counts,aligned=sum(v*v for v in phase.values()),K=K)),flush=True)
for N in (9,30,100,300):run(N)
