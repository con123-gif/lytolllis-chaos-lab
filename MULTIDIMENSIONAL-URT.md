# Multidimensional URT
Actual container execution, Python NumPy:
```python
import numpy as np
from math import pi,e,cos,sin,sqrt
g=pi/e;t=2*pi/((1+sqrt(5))/2)**2
for d in range(1,9):
 v=np.eye(d)[0]; states=[v.copy()]
 for n in range(40):
  for i in range(d):
   for j in range(i+1,d):
    a,b=v[i],v[j];v[i]=cos(t)*a-sin(t)*b;v[j]=sin(t)*a+cos(t)*b
    states.append(v.copy())
  v*=g
 print(d,np.linalg.matrix_rank(np.array(states)/np.linalg.norm(states,axis=1)[:,None]),np.linalg.norm(v)/g**40)
```
Ranks 1,2,3,4,5,6,7,8 respectively. Norm ratios within 7e-15 of unity. Dimensions and lexicographic plane ordering supplied, not emergent. One gain per sweep, not per plane. Rank includes intermediate rotations; not evidence of isotropy, chaos or dimensional selection. Fixed repeated sweep is a scaled orthogonal map. Preserve earlier work. Prior numerical execution claims without tool evidence require independent verification.