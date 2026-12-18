# Full quaternion noise experiment
Executed in container on 18 December 2026, seed 1927, 10000 trajectories per condition. Gaussian SD per coordinate, unit normalization, no phase clipping. Columns: mode sigma N median_deg p90_deg p99_deg fraction_above_45.
```
imag 1e-07 100 0.0003040680851171566 0.0016341692312143346 0.01318457008886481 0.0
imag 1e-07 300 0.0009039602398777911 0.004808402412244186 0.04355061664431758 0.0
imag 1e-07 1000 0.002881299987156027 0.016641909704298578 0.17646755825043978 0.0
full 1e-07 100 0.014688753825895655 0.15074006094091652 2.162587875494423 0.0004
full 1e-07 300 0.11780409189957765 1.272977282913892 20.186993296448495 0.004
full 1e-07 1000 1.1892953564473454 12.65745617732097 69.77417125258859 0.0303
imag 1e-05 100 0.030855151956461595 0.163982964585877 1.4323085547230094 0.0001
imag 1e-05 300 0.08819388399700438 0.5082829078566178 4.165028849709601 0.0012
imag 1e-05 1000 0.29115874259628055 1.6414009460576164 20.610351257519262 0.0045
full 1e-05 100 1.563788444299694 14.02227116165189 72.70094634093878 0.0293
full 1e-05 300 11.626817069163327 61.37627366751224 87.14828968877855 0.1709
full 1e-05 1000 50.58178552725781 82.27985776805065 89.16399601077723 0.571
```
Gemini's supplied prediction of 0.5–1.5 and 30–60 degrees at N=1000 agrees; DeepSeek's modest amplification prediction fails. Endpoint slopes at low noise approximately .98 and 1.91. This does not establish an asymptotic theorem or isolate the fourth pole. Off-equator noiseless first-passage and exact precession coefficient tests outstanding. Plane is RP², not S². SO(3) equivariance alone does not imply plane preservation. Correct quaternion identity bab=a-2(a dot b)b. Prior PLANE-MEMORY.md execution claim also lacks independent tool evidence in the conversation; this new run has actual container output. Credit Cornelius Lytollis, with competing analyses supplied from DeepSeek and Gemini.
