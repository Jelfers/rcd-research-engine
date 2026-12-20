from collections import Counter
from math import comb

def T(n):return n//2 if n%2==0 else 3*n+1

def phase(n):
 if not n:return -1
 t=0
 while n not in (1,4,2):n=T(n);t+=1
 return ((1,4,2).index(n)-t)%3
P=[phase(n) for n in range(101)]
for n in [5,10,20,50,100]:
 h=Counter(); im=Counter(); first=Counter(); cross=Counter()
 for a in range(n+1):
  for b in range(n-a+1):
   c=n-a-b; xs=(a,b,c); q=tuple(sum(P[x]==j for x in xs) for j in range(3)); A,B,C=q
   y=(A+4*B+2*C,4*A+2*B+C,2*A+B+4*C); y=min(y,y[1:]+y[:1],y[2:]+y[:2]);h[y]+=1
   I=A*A+B*B+C*C-A*B-B*C-C*A;im[I]+=1
   first[sum(map(T,xs))]+=1
 print(n,comb(n+2,2),len(h),sorted(im.items()),len(first),min(first),max(first))
 if n==5:print('loops',sorted(h.items()),'first',first)
# paired cancellation and ring map verification
for d in [1,3,4,7,10]:
 for u,v in [(3,0),(2,1),(3,-1),(1,1)]:
  periods=Counter(); cycles=set()
  for a in range(21):
   for b in range(21):
    if not (a or b):continue
    x=(a,b); seen={}; path=[]
    for t in range(1001):
     if x in seen:
      cyc=path[seen[x]:]; periods[len(cyc)]+=1;cycles.add(min(tuple(cyc[i:]+cyc[:i]) for i in range(len(cyc))));break
     if t==1000:break
     seen[x]=t;path.append(x);a0,b0=x
     if a0%2==b0%2==0:x=(a0//2,b0//2)
     else:
      r=u*a0+d*v*b0;s=v*a0+(u+v)*b0;x=(r+r%2,s+s%2)
  print('ring',d,u,v,sum(periods.values()),dict(periods),len(cycles))
