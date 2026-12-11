# Iteration 279 · holdout test on the event-aware L11 grid

Status: complete

Event-aware integration passed the endpoint-residual checks at all 15 knots and three predeclared off-grid points. The held-out errors against those RG roots were as follows.

| Interpolation in log couplings | Max absolute κ error | Max absolute Yukawa error | Max absolute heavy-mass error |
|---|---:|---:|---:|
| Four-corner bilinear | 4.3691% | 7.8107% | 15.0113% |
| Local bilinear on the finer grid | 1.6020% | 1.4855% | 2.9488% |
| Successive shape-preserving cubic | 0.3710% | 0.4549% | 0.9077% |

These are observed maxima over three specific holdouts. The smallest joint contact half-width to one of the six old categories is **1.2259%**, for the interior fractions (0.80, 0.875) against the original (10^9) GeV scalar, (8.627×10^{18}) GeV endpoint. The root has κ=0.0678550 and (y_N=0.2534100), against the category’s displayed 0.0690 and 0.2597. Even allowing ±0.00005 table rounding, the contact width is below 1.24%. Thus the finite 249 category thresholds do not apply unchanged when interior models can compete with the original categories. The result gives no uniform precision guarantee for the rest of the continuous domain.

The script uses the event integration in [274](iter-274-report.md). The endpoint and scalar grids were fixed before testing, and the interpolation polynomials see only the training knots.

Reproduce with `python experiments/2026-12-11-iter279/interpolation.py`. [Full output](../../experiments/2026-12-11-iter279/output-interpolation.txt).
