import numpy as np
rng=np.random.default_rng(192)
M=2000
for s in [0,1e-7,1e-5]:
 b=rng.normal(size=(M,3)); b/=np.linalg.norm(b,axis=1)[:,None]
 a=rng.normal(size=(M,3)); a/=np.linalg.norm(a,axis=1)[:,None]
 normal=np.cross(b,a); normal/=np.linalg.norm(normal,axis=1)[:,None]
 for k in range(1000):
  c=2*np.sum(a*b,axis=1)[:,None]*b-a
  c+=s*rng.normal(size=c.shape); c/=np.linalg.norm(c,axis=1)[:,None]
  b,a=a,c
 n=np.cross(b,a); n/=np.linalg.norm(n,axis=1)[:,None]
 err=np.degrees(np.arccos(np.clip(abs(np.sum(n*normal,axis=1)),0,1)))
 print(s,np.quantile(err,[.5,.9,.99]),np.mean(err>45))
