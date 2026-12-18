# Resource regulation
Actual container execution: equal initial weight per free Lie component, squared gain (π/e)^(2n), global normalization across grades 1..N. Rotation is orthogonal within each grade and does not affect weights.
N, cumulative dimension, mean grade, highest-grade share, first-three share:
4,8,3.129041697904428,0.5087244862538215,0.49127551374617856
8,71,7.241030200993404,0.5672042433278551,0.01720833379032309
16,8800,15.328718428625596,0.5993183005472793,1.3195678583931882e-05
32,277737797,31.368802108234988,0.6133236670724677,3.99897155184452e-12
64,585921665510177230,63.38606286367949,0.6196641759473892,1.7853915600436173e-25
Reproduce with Python/SymPy:
```python
from math import pi,e,log,exp
from sympy import mobius
def dim(n): return int(sum(mobius(k)*2**(n//k) for k in range(1,n+1) if n%k==0)/n)
for N in [4,8,16,32,64]:
    w=[log(dim(n))+2*n*log(pi/e) for n in range(1,N+1)]
    m=max(w); p=[exp(x-m) for x in w]; p=[x/sum(p) for x in p]
    print(N,sum(dim(n) for n in range(1,N+1)),sum((n+1)*x for n,x in enumerate(p)),p[-1],sum(p[:3]))
```
Asymptotic grade weight ~ (2g²)^n/n, so no normalizable infinite-grade distribution. Highest-grade share tends to 1−1/(2g²). This is a no-go for the chosen equal-weight global normalization model, not all resource competition. No physical dimensions derived. Next candidate: local interference and feedback rather than global normalization. Preserve all previous work. Prior historical numerical claims without execution evidence remain unverified.