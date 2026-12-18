import numpy as np
g=np.pi/np.e; phi=(1+np.sqrt(5))/2;c=np.cos(2*np.pi/phi**2)
for p in [1,2,4,8,16,32]:
 r=np.exp(np.random.default_rng(42).uniform(-5,5,20000)); x=np.random.default_rng(43).uniform(-1,1,20000); L=np.zeros_like(r); A=L.copy()
 for n in range(2000):
  t=r**p; d=g*(1+(1-p)*t)/(1+t)**2
  if n>=1000: L+=np.log(np.maximum(abs(d),1e-300)); A+=np.log(np.maximum(abs(2*(1-c)*x),1e-300))
  r=g*r/(1+t); x=c+(1-c)*x*x
 print(p,np.quantile(r,[0,.5,1]),np.median(L)/1000,np.median(A)/1000,np.mean(L>0))
# Independently executed: p32 median radial LE .5559948026197492,
# angular LE -.17569311798352338, positive radial fraction 1.0.
# Final radius range .52858022 to 1.00568519.
# Reduced separable model: coexistence is not emergent coupling.
# p is supplied, not derived; no physical energy or mass claim.
