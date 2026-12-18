import numpy as np
g=np.pi/np.e
rng=np.random.default_rng(42)
r0=np.exp(rng.uniform(-5,5,20000))
for p in [1,2,3,4,8,16,32]:
    r=r0.copy()
    for i in range(2000): r=g*r/(1+r**p)
    s=(g-1)**(1/p)
    print(p,s,1-p*(g-1)/g,np.median(r),np.mean(abs(r-s)<1e-8))
print('threshold',2*g/(g-1))
for p in [14,15,16,20,24,32,48,64]:
    r=.7; logs=[]; h=[]
    for i in range(30000):
        t=r**p
        d=g*(1+(1-p)*t)/(1+t)**2
        r=g*r/(1+t)
        if i>=10000: logs.append(np.log(abs(d))); h.append(r)
    print(p,np.mean(logs),len(np.unique(np.round(h[-1000:],8))),min(h),max(h))
# Executed: threshold 14.84295920199749.
# p=14,15,16,20,24,32,48,64 Lyapunov estimates:
# -.12056859,-.04408166,-.47117132,-.06975497,-.01714009,
# +.55344573,+.35357742,+.24718380.
# p is an assumed saturation order, not derived from URT or physics.
# Positive finite-time exponents are numerical evidence, not proof of chaos.
