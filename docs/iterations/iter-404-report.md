# Iteration 404 · square-root separation at the two alternate light masses

Status: complete

Both stationary references lie inside their recorded brackets. The lower-light reference is at scalar threshold **1928.1084 GeV** and cutoff (7.460951307×10^{18}) GeV. The higher-light reference is at **1847.7644 GeV** and cutoff (1.015769516×10^{19}) GeV.

| Light mass (eV) | Log scalar separation / √depth, at 1/4 and 3/4 | Log portal separation / √depth, at 1/4 and 3/4 |
|---:|---:|---:|
| 0.04857357 | 88.50890, 88.51943 | 2.541880, 2.542111 |
| 0.05342168 | 86.60816, 86.61719 | 2.503191, 2.503389 |

Within each light anchor, the normalized separations change by at most 0.012% between the two prescribed depths. The 400/800 comparison at 1/4 moves the normalized quantities by at most 0.0021% relative. All paired roots pass both endpoint and natural heavy-threshold checks, with largest absolute endpoint residual (2.52×10^{-14}). The largest scaled stationary-system residual is (2.23×10^{-9}).

Compared with the central 388 anchor at matching depth fractions, the lower-light coefficients increase by about **1.17%** for scalar separation and **0.82%** for portal separation. The upper-light coefficients decrease by about **1.01%** and **0.71%** respectively. Square-root scaling remains a good numerical description of the sampled branches at both light inputs, while the coefficients vary materially more than the tested resolution shifts. This is a finite empirical comparison, and the step check at fixed targets is not a uniform error bound or proof of a smooth fold under model changes.

Reproduce with `python experiments/2026-12-11-iter404/edge_scaling.py`. [Full output](../../experiments/2026-12-11-iter404/output-edge-folds.txt).
