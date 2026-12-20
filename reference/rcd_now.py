from fractions import Fraction as F
from collections import Counter
from math import gcd,lcm

def T(n):
 s=-1 if n<0 else 1;n=abs(n);return s*(n//2 if n%2==0 else 3*n+1)
def H(x):return F(T(x.numerator),T(x.denominator))
ops={'off':lambda a,b:b,'+':lambda a,b:a+b,'-':lambda a,b:a-b,'*':lambda a,b:a*b,'/':lambda a,b:a/b}
S=sorted({F(a,b) for a in range(-5,6) for b in range(1,4)})
print('seeds',len(S))
for mode,op in ops.items():
 for adaptive in [False,True]:
  C=Counter(); examples={}
  for a in S:
   for b in S:
    x=(a,b);seen={};path=[]
    for t in range(301):
     if x in seen:
      p=t-seen[x];C[p]+=1;examples.setdefault(p,(a,b,path[seen[x]:]));break
     if t==300:C['cap']+=1;break
     seen[x]=t;path.append(x)
     try:y=op(*x)
     except ZeroDivisionError:C['undefined']+=1;break
     if adaptive:
      d=lcm(x[0].denominator,y.denominator);u=F(1,d);x=(u*T(int(x[0]/u)),u*T(int(y/u)))
     else:x=(H(x[0]),H(y))
     if max(max(z.numerator.bit_length(),z.denominator.bit_length()) for z in x)>2048:C['bits']+=1;break
  print(mode,adaptive,dict(C))
  if examples:
   p=max(examples);a,b,cy=examples[p];print('max',p,a,b,'entry',cy[0],'sum',sum((x+y for x,y in cy),F(0)))
