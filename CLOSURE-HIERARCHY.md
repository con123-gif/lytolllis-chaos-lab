# Closure hierarchy
For f(x)=2x²−1, f^n(cos θ)=cos(2^n θ). Period dividing n implies (2^n±1)θ=2πk. First four closure orders: 1,3; 3,5; 7,9; 15,17. The golden ratio occurs in the unique primitive period-two cosine orbit. All interior periodic points have multiplier ±2^n, by differentiating the cosine identity; endpoint x=1 has multiplier 4^n. Thus no attracting golden orbit in this reduction. The invariant arcsine density has no atoms. No derivation of π/e or golden angle.
Actual container SymPy execution verified factorization for n=1..4 and golden multiplier −4. Reproduce:
```python
import sympy as s
x=s.symbols('x'); f=x
for n in range(1,5):
    f=2*f**2-1
    print(n,s.factor(f-x))
print(s.rem(s.diff(2*(2*x*x-1)**2-1,x),4*x*x+2*x-1))
```
The closure orders are candidate denominators, not necessarily primitive periods. Selection requires additional dynamics or a demonstrated selection mechanism in the full recurrence. Earlier execution claims lacking actual execution records are not certified by this commit.