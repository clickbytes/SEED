# Iteration 388 · square-root scaling of the matched-cutoff pairs

Status: complete

The numerical zero-slope reference lies at scalar threshold **1884.9895 GeV** and cutoff (8.793091875×10^{18}) GeV inside the 368 bracket. The full log-cutoff depth to the original (10^3) GeV root is 0.0002186284. The initial stationary solve missed the scaled derivative-residual gate under default optimizer differencing. A centered outer Jacobian at the already fixed (10^{-4}) width recovered the reference within the gate. The target fractions were unchanged.

| Above-reference depth fraction | Scalar thresholds at 800 steps (GeV) | Log scalar separation / √depth | Log portal separation / √depth |
|---:|---:|---:|---:|
| 1/8 | 1502.108 and 2373.160 | 87.48696 | 2.521067 |
| 1/4 | 1368.567 and 2613.203 | 87.48939 | 2.521120 |
| 3/4 | 1087.032 and 3333.052 | 87.49910 | 2.521333 |

The normalized scalar and portal separations vary by about 0.014% and 0.011% across the three depths. At the 1/4 control, changing from 400 to 800 base RK steps shifts each normalized separation by about 0.0019% relatively. All sampled paired roots reproduce the natural heavy threshold and satisfy both endpoint conditions, with largest absolute root residual (1.40×10^{-16}).

The numerical results support square-root approach of these two local branches as the cutoff approaches the tested minimum. Their portal contrast correspondingly shrinks toward the turning point. This finite step comparison supplies no derivative enclosure or proof of a smooth fold under model changes.

Reproduce with `python experiments/2026-12-11-iter388/fold_scaling.py`. [Full output](../../experiments/2026-12-11-iter388/output-fold.txt).
