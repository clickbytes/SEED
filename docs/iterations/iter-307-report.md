# Iteration 307 · simultaneous internal scale and heavy-mixing match

Status: complete

All six local matches verify equality of both internal coordinates at the same common-neutrino inputs, within the registered 10⁻⁸ tolerance. Across the six pairs, the largest absolute differences are 4.46×10⁻¹³ for normalized ys and 1.44×10⁻¹³ for heavy mixing ratio. Both alignments pass the original physical-coordinate and inverse-chart replay, as well as the exact common-angle and mass checks. All three ratios yield two verified pairs.

| Shared ratio | Example common normalized ys | Example common heavy ratio |
|---|---:|---:|
| 0.0297 | 0.552846364752 | 1.999999889311 |
| 0.0299 | 0.553202091665 | 1.999999932576 |
| 0.0302 | 0.553740596980 | 1.999999856622 |

These are near-boundary matches of internal parameters. In the first example, the dimensionless gates are 0.999885669 and 0.999999980 for 102 and 120, respectively. Neither the finite solutions nor the optimizer status establish that both equalities persist with a substantial interior margin. Three solver statuses are unsuccessful, but the independent forward replay passes in each case. The results remove a compulsory internal-scale or heavy-ratio difference for these models and do not supply a measurement.

Reproduce with `python experiments/2026-12-11-iter307/joint_internal.py`. [Full output](../../experiments/2026-12-11-iter307/output-joint-internal.txt).
