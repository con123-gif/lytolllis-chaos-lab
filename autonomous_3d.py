"""Exploratory model, not original URT. Assumed dimensionless saturation and previous direction rotation axis. No claim of physical energy or chaos regulation."""
import numpy as np
phi=(1+np.sqrt(5))/2; g=np.pi/np.e; th=2*np.pi/phi**2
rng=np.random.default_rng(42)
a=rng.normal(size=(20000,3)); b=rng.normal(size=a.shape)
a*=np.exp(rng.uniform(-5,5,(len(a),1)))/np.linalg.norm(a,axis=1)[:,None]
b/=np.linalg.norm(b,axis=1)[:,None]
for n in range(200):
    r=np.linalg.norm(a,axis=1); u=a/r[:,None]; v=b/np.linalg.norm(b,axis=1)[:,None]
    c=np.sum(u*v,axis=1)
    w=v*c[:,None]+(u-v*c[:,None])*np.cos(th)+np.cross(v,u)*np.sin(th)
    b,a=a,w*(g*r/(1+r*r))[:,None]
    if n in (0,9,49,199): print(n+1,np.quantile(np.linalg.norm(a,axis=1),[0,.5,1]),np.quantile(np.sum(w*u,axis=1),[0,.5,1]))
print('radius',np.sqrt(g-1),'radial multiplier',2/g-1)
c=np.cos(th); x=.1234567; logs=[]; hist=[]
for n in range(10000):
    x=c+(1-c)*x*x
    if n>=1000: logs.append(np.log(abs(2*(1-c)*x))); hist.append(x)
print('angular LE',np.mean(logs),'last',hist[-8:])
# Executed output: radius .3946230477188601; radial multiplier .7305119588645301
# angular LE -.17569311798352366; cycle -.7353235098586998,.20202762817376196,-.6664578849180327,.03431150224934454
# 200-step radius min/median/max all .39462305 to displayed precision.
