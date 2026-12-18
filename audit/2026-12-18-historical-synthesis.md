# Historical synthesis, 18 December 2026
Sources: North star tuning_2025-10-12_182728 (1).pdf; Urt_2025-10-16_195050_Clean_Final (1).pdf; clay_2025-12-22_144444.pdf; urt_full_claim_ledger.json; urt_reproducibility_matrix.json; run_chaos_to_structure.py; RESULTS(2).txt; urt_bounded_chaos_lyapunov.py.
## Dependency chain
October 12 Chebyshev cascade f(p)=(pi/e)T_d(p)+p/phi: retain recurrence, reject global boundedness (d=1 escapes).
October 16 controller: retain branchwise contraction and absorbing bound; discontinuity at +/-pi prevents global Lipschitz proof. Strict contraction cannot itself sustain positive Lyapunov exponent.
December 22 fluid paper: NaN is not proof of singularity; proposed dissipative regulator changes PDE; required coercivity is assumed, not established. Universal margin remains unverified; historical refinement explicitly targets 0.15.
July 2026 geometry: 100/100 archived trials for supplied N=2,3,4,6,12 on sphere. Historical gradient-only ablation also selects icosahedron; no URT-specific selection demonstrated.
August audit: 50 scripts, 41 executed, 9 blocked, 16 exact, 20 conditional, 14 fitted (historical classifications, not fresh reruns). Finite Hodge, Clifford and representation identities survive conditional on chosen geometry. Physical interpretation and scale open.
August bounded-chaos engine: invariant radius 9/13 and fourth-power feedback supplied; phase doubling yields ln2, radial multiplier 5-4pi/e. No fresh ensemble run verified here.
November Hamiltonian and spatial propagation: archived verification only; canonical dynamics and geometry supplied.
## Fresh execution
Recovered skew-product source, independently executed with Python math:
```python
import math
A=math.sqrt(4/3)/4; th=2.4; b=.25
for y in [.3141592653589793,.123456789,.372822,.653245]:
    p=0; lp=lm=mx=0
    for i in range(101000):
        if i>=1000:
            lp+=math.log(abs(4-8*y))
            lm+=math.log(abs(A*(1-th*math.cos(p))))
            mx=max(mx,abs(p))
        p=A*(p-th*math.sin(p))+b*(2*y-1)
        y=4*y*(1-y)
    print(lp/100000,lm/100000,mx)
```
Output:
0.6931606358065243 -0.9385342840772047 0.36508845936120815
0.6931213814046175 -0.9386032175756259 0.36509787497223134
0.6931495509484935 -0.9386155944874938 0.3651016081681741
0.6931479690723417 -0.9386882036645452 0.36510641542893835
q=0.404145188432738; absorbing invariant interval radius=0.41956529534842774. On that interval derivative magnitude <=q, so gate is contracting and bounded. Driver exponent ln2 for typical logistic initial conditions. This is driven chaos with contracting response, not autonomous chaos generation or evidence of universal margin. No geometry assumed.
## Status
Partial synthesis, not exhaustive PDF review. Original files unchanged. Earlier claims of fresh 10000-radius ensemble run not supported by execution record; do not count as reproduced. Research bots not used.
