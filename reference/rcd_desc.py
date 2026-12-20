exec(open('rcd_now.py').read().split("print('seeds'")[0])
import sympy as sp
for mode,a,b,adaptive in [('+',F(-3,2),F(-5,2),False),('-',F(-5),F(-5,3),False),('+',F(-3,2),F(-4,3),True)]:
 x=(a,b);seen={};path=[]
 while x not in seen:
  seen[x]=len(path);path.append(x);y=ops[mode](*x)
  if adaptive:
   u=F(1,lcm(x[0].denominator,y.denominator));x=(u*T(int(x[0]/u)),u*T(int(y/u)))
  else:x=(H(x[0]),H(y))
 cy=path[seen[x]:];v=sum((a+b for a,b in cy),F(0));g=sum((abs(a)+abs(b) for a,b in cy),F(0));d=sum((abs(cy[(i+1)%len(cy)][j]-z[j]) for i,z in enumerate(cy) for j in range(2)),F(0));print(mode,adaptive,'entry',seen[x],'period',len(cy),'net',v,'gross',g,'disp',d,'factors',sp.factorint(abs(v.numerator)),sp.factorint(v.denominator))
 # decompose each state into signed numerator units, denominator retained; compare aggregate next step to H
 same=0;err=F(0);maxerr=F(0)
 for z in cy:
  for r in z:
   h=F(4*r.numerator,T(r.denominator));e=h-H(r);same+=e==0;err+=abs(e);maxerr=max(maxerr,abs(e))
 print('decomposition',same,2*len(cy),err,maxerr)
