# Iteration 202 · matching-phase continuation reaches zero mismatch

Status: complete

The [registered continuation](iter-202.md) resumed from the three [iteration 201](iter-201-report.md) witnesses. Four seeded paths in each component used the five fixed scales of the starting mismatch. The corrected calculation recovers the original witness gate, phase and mass when evaluated at the starting coordinates and phase. A provisional run used conditioned coordinates in the physical holdout evaluator. Its reported phase and mass values were withdrawn and the unchanged protocol rerun.

All twelve corrected endpoints at η=0 satisfy the joint gate and lie in the second CP half-circle.

| Operator | Alignment | Best zero gate | Leptonic δ | mββ (meV) | Limiting observable |
|---|---|---:|---:|---:|---|
| (3,1/2,3/2) | 120 | 0.956479 | 245.93576° | 2.500789 | sin²θ12 |
| (6,2/3,9/2) | 120 | 0.997534 | 246.49253° | 2.487922 | quark α |
| (6,2/3,9/2) | 102 | 0.997943 | 244.64753° | 3.141294 | sin²θ12 |

The gate compares marginal tolerances, so these numbers are not significance values. [Iteration 204](iter-204-report.md) reproduces the selected endpoints independently. [Iteration 206](iter-206-report.md) reaches the same qualitative conclusion by solving the double mass ratio before searching, with different seeds and witnesses. No independent measurement was collected and no evidence bits were assigned.

Reproduce with `python experiments/2026-12-11-iter202/path_continuation.py`. [Full output](../../experiments/2026-12-11-iter202/output-path-continuation.json).
