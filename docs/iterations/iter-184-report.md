# Iteration 184 · analytic phase elimination retrieves the rare alignment

The [registered solver](iter-184.md) expressed all angle gates as trigonometric inequalities in the second phase. The discrete mask matched the original oracle at every action. All continuous witnesses passed the original full observable evaluator to the registered tolerance. Exactly 264 bases for alignment 102 and two bases for 120 were feasible, with no additional base made feasible by interpolation of the second phase. The gain comes from checking all phase possibilities for each sampled base.

| Alignment | Balanced discrete hits | Balanced analytic hits | Median first discrete query | Median first analytic query |
|---|---:|---:|---:|---:|
| 102 | 12/12 | 12/12 | 238.5 | 18 |
| 120 | 0/12 | 9/12 | — | 1,126 |

Medians are conditional on finding an answer within 1,536 queries per alignment. A discrete query checks one grid choice. An analytic base query uses an SVD and computes the feasible phase intervals, so the query counts do not measure equal arithmetic work. This instrument result establishes a way to shrink a future RL action space without skipping the rare branch. It does not award physical evidence or a sealed prediction.

Run `python experiments/2026-12-10-iter184/phase_elimination.py`. [Full output](../../experiments/2026-12-10-iter184/output-phase.txt).
