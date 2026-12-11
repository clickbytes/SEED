# Iteration 213 — Independent control of the expanded class

Status: complete

Independent SVD, invariant phase and Takagi calculations confirm the strongest feasible witness per alignment in 209. The charged reconstruction uses the saved inverse root, but the joint gate is recomputed. The 120 joint gate exceeds its shared gate (0.6001983852) because the held-out quark ratio sets the score.

| Alignment | Joint gate | Leptonic CP phase | Effective mass |
|---|---:|---:|---:|
| 102 | 0.5537633980 | 108.808168° | 3.129446 meV |
| 120 | 0.6008690480 | 100.126091° | 2.628970 meV |

Both tree-level full determinants are real and positive with the registered heavy-row sign −1. This is not a loop-level or UV check.

Reproduce with `python experiments/2026-12-11-iter213/independent_209_audit.py`. [Full output](../../experiments/2026-12-11-iter213/audit-results.json).
