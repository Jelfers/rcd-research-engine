from collections import Counter
from math import gcd
for c in [1,3,5,7,9,11,13,15,23]:
 periods=Counter(); cycles=set(); stages=Counter(); coupling=Counter(); total=0
 for a in range(21):
  for b in range(21):
   if not(a or b):continue
   x=(a,b); seen={}; path=[]
   for t in range(1001):
    if x in seen:
     e=seen[x]; cyc=path[e:]; periods[len(cyc)]+=1; cycles.add(min(tuple(cyc[i:]+cyc[:i]) for i in range(len(cyc)))); break
    if t==1000: e=len(path);cyc=[];periods[0]+=1;break
    seen[x]=t;path.append(x);u,v=x
    x=(u//2,v//2) if not(u%2 or v%2) else (c*u+u%2,c*v+v%2)
   for i,(u,v) in enumerate(path):
    s='unresolved' if not cyc else 'pre' if i<e else 'loop';stages[s]+=1
    if u%2!=v%2:
     m=(v if u%2 else u)//2
     if m: coupling[s]+=1; assert ((2*c-1)*m)% (2*c-1)==0
 print(c,dict(sorted(periods.items())),len(cycles),dict(stages),dict(coupling),flush=True)
