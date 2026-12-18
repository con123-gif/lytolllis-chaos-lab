# Signed memory benchmark 001
Executed Python memory_bit.py, seed 351, 400 balanced binary trials per cell, 1000 steps. Encode sign of J, decode sign of a(3-4d). Gaussian amplitude perturbations applied each step, clipped to physical simplex. No fitted parameters; amplitudes, noise levels and horizon are experimental choices.

| J magnitude | noise SD | correct / 400 |
|---|---|---|
| .01 | 0 | 345 |
| .01 | 1e-7 | 339 |
| .01 | 1e-5 | 326 |
| .003 | 0 | 394 |
| .003 | 1e-7 | 399 |
| .003 | 1e-5 | 303 |

Smaller amplitude improves noiseless retention but can worsen retention under stronger absolute noise. Independent random streams; apparent improvement at tiny noise is not evidence of benefit. No conventional memory baseline yet. This is a simulated one-bit readout, not a hardware device or demonstrated AI improvement.
