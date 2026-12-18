# Dual-pole experiment
Executed NumPy dual_pole.py, seed 351, 10000 positive-bit trials per amplitude, 1000 steps, Gaussian amplitude noise SD 1e-5, physical clipping. Sign symmetry justifies positive-bit testing.
Raw counts:
0.003 7608
0.005 8218
0.006 8460
0.007 8395
0.008 8374
0.009 8265
0.010 8116
0.012 7761

Interior optimum supported, observed maximum 84.60% at .006; predicted .0068-.0079 and 86-89% not confirmed quantitatively. Nearby amplitudes statistically close. Exact kick delta J=xi/(3-4d) has pole at d=.75; coupled Cauchy accumulation remains conjectural. Gaussian random-walk baseline at J=.003 has analytic error approximately 1.2e-21 under matched additive noise in its stored coordinate. No hardware advantage established. Earlier MEMORY-BIT-RESULTS.md execution claim lacks independent execution record in this session; treat as unverified pending rerun. Proposed future tests: noise exponent, matched baseline, phase-guarded read/write, refresh, independent repetition and Class II comparison.
