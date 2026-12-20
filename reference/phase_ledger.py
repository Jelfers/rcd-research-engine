exec(open('/tmp/phase.py').read().split('for n in [9,')[0])
# vectorized simultaneous trajectories, only active states; track prime valuations for selected primes
x=np.arange(1,N+1,dtype=np.int64); phase=p[1:]; times=t[1:]; primes=[2,3,5,7,11,13]
counts=np.zeros((3,2),dtype=np.int64); vol=counts.copy(); state=np.zeros((3,len(primes)),dtype=np.int64); disp=state.copy(); entry=np.zeros(3,dtype=np.int64)
for k in range(int(times.max())):
 mask=times>k; a=x[mask]; g=phase[mask]; odd=a%2==1; b=np.where(odd,3*a+1,a//2); d=np.abs(b-a)
 for j in range(3):
  m=g==j
  for o in [0,1]:
   z=m&(odd==o);counts[j,o]+=z.sum();vol[j,o]+=d[z].sum()
  for i,r in enumerate(primes):
   state[j,i]+=np.count_nonzero(m&(a%r==0));disp[j,i]+=np.count_nonzero(m&(d%r==0))
 x[mask]=b
print('counts even odd',counts);print('vol minus plus',vol);print('state',state);print('disp',disp);print('entry sums',np.bincount(phase,weights=x));print('net',vol[:,1]-vol[:,0]);print('start sums',np.bincount(phase,weights=np.arange(1,N+1)))
