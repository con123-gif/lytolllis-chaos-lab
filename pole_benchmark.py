import numpy as np
rng=np.random.default_rng(918)
M=20000; N=1000; J=.003; s=1e-5
for mode in ['raw','positive','rotation','integrator']:
 d0=(1-np.cos(2*np.pi*rng.random(M)))/2
 d=d0.copy()
 if mode=='raw':
  a=J*(3-4*d0)
  for _ in range(12): a=J*(3-4*(1-a*a)*d0)
  d=(1-a*a)*d0
 elif mode=='positive': a=J*(2-d)
 elif mode=='rotation': a=J*np.exp(2j*np.pi*d)
 else: a=np.full(M,J)
 for _ in range(N):
  if mode=='raw':
   a,d=a*(1-4*d),4*d*(1-a*a-d)
   b=np.sqrt(np.maximum(0,1-d)); a=np.clip(a+s*rng.standard_normal(M),-b,b)
  elif mode=='positive':
   dn=np.clip(4*d*(1-a*a-d),0,1); a=a*(2-4*d*(1-d))/(2-d)+s*rng.standard_normal(M); d=dn
  elif mode=='rotation':
   dn=np.clip(4*d*(1-abs(a)**2-d),0,1); a=a*np.exp(2j*np.pi*(dn-d))+s*(rng.standard_normal(M)+1j*rng.standard_normal(M)); d=dn
  else: a+=s*rng.standard_normal(M)
 if mode=='raw': read=a*(3-4*d)
 elif mode=='rotation': read=(a*np.exp(-2j*np.pi*d)).real
 else: read=a
 print(mode, int(np.sum(read<=0)),float(np.mean(read)),float(np.mean(a.real<0)))
