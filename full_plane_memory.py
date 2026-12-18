import numpy as np
rng=np.random.default_rng(1927)
M=10000
def unit(q): return q/np.linalg.norm(q,axis=1)[:,None]
def mul(a,b):
 s,u=a[:,:1],a[:,1:]; t,v=b[:,:1],b[:,1:]
 return np.concatenate((s*t-np.sum(u*v,axis=1)[:,None],s*v+t*u+np.cross(u,v)),axis=1)
def inv(a): return a*np.array([1,-1,-1,-1])
def normal(a,b): return unit(np.cross(a[:,1:],b[:,1:]))
for mode,s in [('imag',1e-7),('full',1e-7),('imag',1e-5),('full',1e-5)]:
 a=unit(np.column_stack((np.zeros(M),rng.normal(size=(M,3))))); b=unit(np.column_stack((np.zeros(M),rng.normal(size=(M,3))))); n=normal(a,b)
 for k in range(1000):
  c=mul(mul(mul(mul(a,a),b),inv(a)),inv(b)); noise=s*rng.normal(size=c.shape)
  if mode=='imag': noise[:,0]=0; c[:,0]=0
  b,a=a,unit(c+noise)
  if k+1 in (100,300,1000):
   e=np.degrees(np.arccos(np.clip(abs(np.sum(normal(a,b)*n,axis=1)),0,1)))
   print(mode,s,k+1,*np.quantile(e,[.5,.9,.99]),np.mean(e>45),flush=True)
