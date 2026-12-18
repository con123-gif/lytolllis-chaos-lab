Executed locally, seed 918, 20000 positive-bit trials per architecture, N=1000, J=.003, Gaussian SD 1e-5 per real coordinate.
Output (mode, errors, mean read, raw negative fraction):
raw 4914 0.006805714865621599 0.412
positive 0 0.004390302803093421 0.0
rotation 0 0.003002637095664623 0.33455
integrator 0 0.0029946560229044995 0.0

Initial unclipped positive/rotation maps overflowed; revised maps clip phase to [0,1], which may alter or extinguish chaos. Zero errors is not proof of zero error probability (95% upper bound about 0.00015). Rotation is an engineered orthogonal coordinate transform, not derived from the SU(2) word; exact decoded noise is isotropic Gaussian if phase is known exactly. Raw sign masking is not cryptographic secrecy. Positive envelope drift in supplied derivation has reversed sign: J'=J H/(H+4da²), hence 1/J'-1/J=4d J(2-d)^2/H, positive for J>0. Phase clipping modifies this identity. Repetition and independent fixed-grid interference tests not yet executed. Earlier sweep execution claims require independent verification; do not use as certified raw data without rerun.
