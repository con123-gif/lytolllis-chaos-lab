import numpy as np
g=np.pi/np.e
rng=np.random.default_rng(42)
r0=np.exp(rng.uniform(-5,5,20000))
for p in [1,2,3,4]:
    r=r0.copy()
    for i in range(200): r=g*r/(1+r**p)
    print(p,r.min(),np.median(r),r.max(),(g-1)**(1/p))
# Executed medians: .1557273497909572, .39462304771886,
# .5380074599359475, .6281902957853297.
# These are radial recurrences, not chaotic spatial systems.
# Saturation exponent is an assumed model choice. Stability does not establish universality.
