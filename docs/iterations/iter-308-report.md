# Iteration 308 · portal contrast among common-heavy-mass pairs

Status: complete

All 40 individual roots, including the 800-step midpoint controls reused from 304, pass the light-mass and natural-threshold checks. The largest restored absolute F1/F2 residual is (7.11×10^{-17}). At each of the ten tested pair-and-mass combinations, the higher cutoff requires the higher portal coupling.

| Log cutoff fractions | Midpoint relative portal contrast | Lower-quartile relative portal contrast |
|---|---:|---:|
| 0 and 0.20 | +0.64754% | +0.64833% |
| 0.20 and 0.50 | +0.96270% | +0.96498% |
| 0.50 and 0.80 | +0.94750% | +0.95156% |
| 0.50 and 1 | +1.57752% | +1.58152% |
| 0.80 and 1 | +0.62257% | +0.62615% |

The absolute portal gaps span 0.000408–0.001027. Changing the base RK count alters any gap by at most (8.51×10^{-12}), which is far smaller than the observed contrasts. The equal-relative portal interval half-width at which the pair would first touch ranges from 0.31032% to 0.78456% under the box metric of 249, including no theoretical or experimental uncertainty.

The portal therefore distinguishes the sampled pairs even where their heavy masses match exactly. It is a candidate conditional discriminator, and using it as a physics test would require a separately defined observable sensitive to the same coupling together with uncertainty and model comparisons. These finite targets give no assertion about every point between them or other solution branches.

Reproduce with `python experiments/2026-12-11-iter308/portal_pairs.py`. [Full output](../../experiments/2026-12-11-iter308/output-portal-pairs.txt).
