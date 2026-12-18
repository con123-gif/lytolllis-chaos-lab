import numpy as np
rng=np.random.default_rng(781)
M=12000; N=1000
for s in [1e-7,1e-6,1e-5,1e-4]:
 for j in .006*(s/1e-5)**(1/3)*np.array([.5,.75,1,1.25,1.5,2]):
  d0=(1-np.cos(2*np.pi*rng.random(M)))/2
  a=j*(3-4*d0)
  for _ in range(12): a=j*(3-4*(1-a*a)*d0)
  d=(1-a*a)*d0
  for _ in range(N):
   a,d=a*(1-4*d),4*d*(1-a*a-d)
   b=np.sqrt(np.maximum(0,1-d)); a=np.clip(a+s*rng.standard_normal(M),-b,b)
  print(f'{s:.0e},{j:.9g},{np.sum(a*(3-4*d)<=0)}',flush=True)
