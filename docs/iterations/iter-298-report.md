# Iteration 298 · sampled brackets for the L11 tangency transition

Status: complete

All 12 tangency roots passed the minimum-residual check. At both the reduced and full Planck endpoint, the two lower Yukawa offsets give strictly interior minima, and the two higher offsets give boundary minima with negative left slope. The inner offsets reproduce the same classification at 400 and 800 base RK steps.

| Endpoint | Interior-side (y_N) | Boundary-side (y_N) | Interior-side scale divided by endpoint | Boundary-side left slope |
|---|---:|---:|---:|---:|
| Reduced Planck | 0.1739019934 | 0.1749019934 | 0.9962289191 | −1.70316×10⁻⁷ |
| Full Planck | 0.2736315774 | 0.2746315774 | 0.9858435383 | −5.85198×10⁻⁷ |

These are adjacent sampled pairs separated by 0.001 in (y_N). They bracket the simultaneously solved F1/F2 centers by construction and locate the observed change of classification. The condition (min λ=0) holds on both sides. The boundary-side samples fail the extra zero-slope equation, while interior-side samples touch below the cutoff. The relative difference in the two interior-side minimizing scales under step doubling is below (3.2×10^{-8}) in each case.

The bracket concerns the sampled neighborhood of each center. It does not certify a unique transition, a monotonic continuum, or feasibility outside these Yukawa ranges.

Reproduce with `python experiments/2026-12-11-iter298/transition.py`. [Full output](../../experiments/2026-12-11-iter298/output-transition.txt).
