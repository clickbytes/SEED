# Iteration 177 · conditioning on the mass ratio recovers viable CSD2 configurations

The [registered calculation](iter-177.md) solved the subdominant amplitude exactly at each phase and mass-ratio section. Only the smaller root entered the earlier amplitude range. All 96 phases remained in range in each section. Both alignments passed the mass-ratio reconstruction control with worst absolute SVD error below 9.4 × 10⁻¹⁷.

| Squared splitting ratio | Eligible 102 grid points | Eligible 120 grid points | Lowest log loss |
|---:|---:|---:|---:|
| 0.02900 | 228 | 196 | 0.71143 |
| 0.02990 | 228 | 198 | 0.01379 |
| 0.03080 | 198 | 204 | 0.69899 |

At the central ratio, the best squared mixing sines were (0.310012, 0.472137, 0.0225202). The conditioned RL policy found eligible points in 6/12 runs, versus 5/12 under uniform sampling, with median best loss 0.81388 versus 0.98183. Both had 1,536 queries per run. That difference does not establish a robust advantage. Independent reruns reproduced both the earlier and current recorded output.

The earlier empty grid no longer gives a reason to discard the reduced CSD2 family. This comparison both eliminated amplitude discretization and refined the remaining grids, so it does not isolate the effect of those changes. The counts apply to three sections, with boundaries and marginal widths fixed in advance. The observations used for fit give no evidence bits. The CP phase and Majorana mass never entered the reward. A follow-up can profile their predictions across all eligible configurations, then test independent-data precision and the search charge before recording any forecast. [Original model](https://arxiv.org/pdf/1808.09364).

Run `python experiments/2026-12-10-iter177/conditioned_policy.py`. [Full output](../../experiments/2026-12-10-iter177/output-conditioned.txt).
