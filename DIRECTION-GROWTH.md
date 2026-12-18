# Direction growth
Retain original URT g=π/e, θ=2π/φ². Test formal tensor algebra, not physical space. Actual container execution:
```python
import numpy as np
p=(1+5**.5)/2; g=np.pi/np.e; t=2*np.pi/p**2
A=np.array([1.,0.]); B=g*np.array([np.cos(t),np.sin(t)])
C=np.outer(A,B)-np.outer(B,A)
D=np.einsum('i,jk->ijk',A,C)-np.einsum('ij,k->ijk',C,A)
E=np.einsum('i,jk->ijk',B,C)-np.einsum('ij,k->ijk',C,B)
print(np.linalg.matrix_rank([A,B]),np.linalg.norm(C),np.linalg.matrix_rank([D.ravel(),E.ravel()]))
```
Output: 2, 1.1040519315715667, 2. C entries off diagonal ±0.78068261. Cumulative graded dimensions 2,3,5. Tensor algebra and bracket are new structural assumptions. This is the free Lie algebra on two independent generators through degree three; any independent pair gives the same ranks, so no special selection by π,φ,e is demonstrated. Higher degrees continue growing (Witt formula). No physical axes or dimension selection established. Existing archives unchanged.