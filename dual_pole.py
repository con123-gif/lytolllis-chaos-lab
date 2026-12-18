import numpy as np
rng=np.random.default_rng(351)
M=10000; N=1000
for j in [.003,.005,.006,.007,.008,.009,.01,.012]:
    d0=(1-np.cos(2*np.pi*rng.random(M)))/2
    a=j*(3-4*d0)
    for _ in range(12): a=j*(3-4*(1-a*a)*d0)
    d=(1-a*a)*d0
    for _ in range(N):
        a,d=a*(1-4*d),4*d*(1-a*a-d)
        a=np.clip(a+1e-5*rng.standard_normal(M),-np.sqrt(np.maximum(0,1-d)),np.sqrt(np.maximum(0,1-d)))
    print(j,int(np.sum(a*(3-4*d)>0)),flush=True)
