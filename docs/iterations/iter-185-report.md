# Iteration 185 · profiled RL retrieves more rare actions across the catalogue

The [registered search](iter-185.md) examined all 29 scale-equivalent classes. Four had quark-mass-consistent nodes. On 36,864 retained bases across both alignments, only (6,2,3/2) yielded complete solutions: 264 bases for 102 and two for 120. Maximizing the lower envelope of six sinusoids matched the root-and-midpoint feasibility control exactly on both reference grids. The original full evaluator validated witnesses for both alignments.

| Policy | 102 hits | 120 hits | Median best slack, 102 | Median best slack, 120 |
|---|---:|---:|---:|---:|
| Uniform | 12/12 | 1/12 | 0.72029 | −0.08503 |
| RL | 12/12 | 5/12 | 0.72117 | −0.06346 |

Both policies used the identical analytic profiling oracle, with 1,536 queries per alignment in each matched run. Slack is in scaled inequality units. Nonnegative slack is feasible. The higher rare-action retrieval on this run is an algorithm result on a fixed reduced grid, with 12 seeds and only two rare bases. It is not evidence that the advantage transfers to other families or continuous quark coordinates. Four valid classes instead of the earlier single class also explain why the current uniform rate is lower than the single-class 9/12 run.

A future measurement has not evaluated a frozen new prediction from this search. No evidence bits were allocated. Run `python experiments/2026-12-10-iter185/profiled_policy.py`. [Full output](../../experiments/2026-12-10-iter185/output-profiled.txt).
