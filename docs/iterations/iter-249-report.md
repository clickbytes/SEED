# Iteration 249 · hypothetical precision for separating L11 categories

Status: complete

For two positive predictions (a \le b), intervals with common fractional half-width ε first touch at ((b-a)/(a+b)). The joint two-coordinate boxes touch when both projections touch or overlap, so the pair threshold is the larger of the two scalar thresholds. Guaranteed separation of all pairs in a group requires ε strictly below the smallest pair threshold. The table gives conservative lower bounds after expanding every printed coupling by half its last decimal place, rounded downward.

| Category to distinguish | Other category | κ alone | (y_N) alone | Both jointly |
|---|---|---:|---:|---:|
| Endpoint | Fixed scalar threshold | 0.2622% | 2.4240% | 2.4240% |
| Scalar threshold | Fixed endpoint | 9.4444% | 0.3104% | 9.4444% |
| Endpoint | Both scalar thresholds allowed | 0.2622% | 2.0954% | 2.4240% |
| Scalar threshold | All three endpoints allowed | 7.9326% | 0.3104% | 9.0981% |

Pooling the scalar thresholds weakens the endpoint distinction based on Yukawa alone. The portal value resolves that limiting cross-threshold pair in the joint test, restoring the fixed-threshold guarantee. Pooling endpoints weakens the scalar distinction based on κ alone from 9.4444% to 7.9326%, while the joint boxes recover a guarantee below 9.0981%. This quantifies complementarity under the stipulated box metric on the six recorded points. The ranges neither represent realistic measurement errors nor account for theory uncertainty, correlations or unsampled continuously varying inputs.

The script reads the hashed L11 snapshot and parsed roots from [240](iter-240-report.md). The response directions are checked independently as finite secants in [247](iter-247-report.md).

Reproduce with `python experiments/2026-12-11-iter249/resolution.py`. [Full output](../../experiments/2026-12-11-iter249/output-resolution.txt).
