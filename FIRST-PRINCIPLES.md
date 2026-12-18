# First-principles reset
The retained-state commutator A²BA⁻¹B⁻¹ is motivated by comparing AB and BA, but is not inevitable. Executed exhaustive Python enumeration of reduced words of lengths 1,3,5 with net A exponent 1, net B exponent 0 and B present.
Counts: 0,2,16.
Length 3: BAb bAB.
Length 5: AABab AAbaB ABAba ABabA AbABa AbaBA aBAAb aBAbA abAAB abABA BAAba BabAA BBAbb bAABa baBAA bbABB.
Lowercase denotes inverse.
Reproduce:
```python
import itertools
for n in (1,3,5):
 w=[]
 for t in itertools.product((1,-1,2,-2),repeat=n):
  if any(a==-b for a,b in zip(t,t[1:])): continue
  if t.count(1)-t.count(-1)!=1 or t.count(2)!=t.count(-2) or 2 not in t: continue
  w.append(''.join({1:'A',-1:'a',2:'B',-2:'b'}[i] for i in t))
 print(n,len(w),w)
```
Three-letter words are conjugations and preserve conjugacy class. No proof of unique selection, physical emergence or necessity of SU(2). Net exponent conditions are chosen assumptions. Earlier numerical claims without actual execution records must be independently rerun. This enumeration was executed in the container. Next question: classify these words by exact invariants and dynamical properties without selecting for desired physical outputs.