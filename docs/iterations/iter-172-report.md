# Iteration 172 · E16 plus a CP phase has a narrow information budget

The [registered calculation](iter-172.md) (local commit ea0e9fc) gives the conditional phase precision needed, even for a measurement centred exactly on the model. The uncertainty combines predictive and experimental errors. There is no model-description charge in the table.

| Trials charged | Required phase width, ideal x measurement | Required phase width, x error 0.015 | Additional independent three-bit coordinates, x error 0.015 |
|---:|---:|---:|---:|
| 1 | <4.8061° | <2.9468° | 2 |
| 16 | <0.30038° | <0.18417° | 4 |
| 512 | <0.009387° | <0.005756° | 5 |
| 28,800 | <0.00016688° | <0.00010232° | 7 |

Substitution into the covariance determinant returned exactly the target within the registered numerical tolerance in all 24 cases. The conditional phase width accounts for local correlation with x. The table assumes a Gaussian local likelihood and a flat joint null, and grants the original E16 gross ceiling. Using one extra three-bit observable as a planning unit does not establish that the real data will deliver that information. Correlated measurements need a joint likelihood and a calibrated null.

The two-observable search fails the registered one-degree planning gate. Keep E16 and its existing prospective decision rule. In a new search, require a mechanism that links several distinct observables, and budget for their conditional precision and the family code before training. The 28,800 row illustrates the cost of the old search scale and does not charge those historical trials to E16.

Reproduce with `python experiments/2026-12-10-iter172/joint_budget.py`. [Full output](../../experiments/2026-12-10-iter172/output-budget.txt).
