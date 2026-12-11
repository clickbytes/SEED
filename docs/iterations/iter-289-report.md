# Iteration 289 · inverse-Gram charged completion along the reflected crossing

Status: complete

Both alignments pass the original dimensionless gate and inverse-chart replay at **identical oscillation inputs and atmospheric normalization** along the reflected crossing. Of eleven ratios, five yielded at least one independently verified pair. At the smallest passing tested ratio, 0.0297, the common values are δ=255.791760050°, sin²θ12=0.315396791, sin²θ23=0.447, sin²θ13=0.02270457184752106, atmospheric splitting 0.00250456164081 eV² and solar splitting 7.43854807321×10⁻⁵ eV². Both forward masses are 3.000 meV after the same scale adjustment and both use η=0. At this ratio the best members have the same operator (3, 4.5, 1/6), quark sign assignment (+,−), and positive quark orientation. The 120 gate is 0.999797690 with heavy-mixing ratio 1.999595380. The 102 gate is 0.977728479 with heavy ratio 1.955456958. Inverse reconstruction errors are below 2.7×10⁻¹⁴ for these members and the mass residuals are below 10⁻¹² meV.

| Ratio | Best verified 120 epigraph value | Does a verified 102/120 pair pass? | Splitting rectangles containing the point |
|---|---:|:---:|---|
| 0.02957908008546 | 1.000113587 reached, unverified as a fit | No | all four |
| 0.0296 | 1.000057600 reached, unverified as a fit | No | all four |
| 0.0297 | 0.999797690 | Yes | both one-error and both three-error |
| 0.0299 | 0.999289642 | Yes | both three-error |
| 0.0302 | 0.998549983 | Yes | both three-error |
| 0.0305 | 0.997839622 | Yes | none |
| 0.0308 | 0.997161738 | Yes | none |

The last row of the previous fixed-point search remains a finite miss. Moving along the crossing changes the shared phase and angle as well as the ratio, and the normalization is chosen so that the kinematic equal mass is 3 meV by homogeneity. The original reflected angular box of 269 still separates both models. The new witnesses lie outside that box, and the positive tests are numerical forward reconstructions, not claims about a full external joint likelihood. Marginal tabulations label the sensitivity rectangles of 261.

Reproduce with `python experiments/2026-12-11-iter289/charged_curve.py`. [Full output](../../experiments/2026-12-11-iter289/output-charged-curve.txt).
