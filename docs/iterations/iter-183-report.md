# Iteration 183 · coupled RL retrieves the common branch and misses the rare branch

The [registered search](iter-183.md) kept 3,221 quark tuples of 9,261 and selected 16 by charged-angle ranks before seeing any neutrino reward. The exhaustive grid contained 884,736 actions. It yielded **1,586 feasible actions for CSD2-102 and two for CSD2-120**. Their minimum gates were 0.89293 and 0.91430, respectively.

| Policy | 102 hits | 120 hits | Both found | Median best gate |
|---|---:|---:|---:|---:|
| Uniform | 11/12 | 0/12 | 0/12 | 0.90775 |
| Factorized RL | 12/12 | 0/12 | 0/12 | 0.90034 |
| Phase-conditioned RL | 12/12 | 0/12 | 0/12 | 0.90775 |

Each run had 3,072 queries. For a fixed uniform policy with replacement, the per-run probability of at least one of the two rare grid actions is 1−(1−2/884736)^3072 ≈ 0.0069. Missing the rare branch under this budget is unsurprising, including for uniform sampling. The more expressive policy did not improve the median over uniform. The point scoring and quark mask were shared, so the results compare policies on the same support. Rare action counts depend on the representative quark nodes, number of phase nodes, and mass-ratio sections. They do not measure prior probabilities or physical model evidence.

The search goal needs multiple surviving classes to remain discoverable. This test supports comparing an alignment-balanced sampling budget to shared-reward training at the same cost, before reporting absence from RL as physical evidence. The exact support provides rare targets for that control without fitting CP or Majorana observables. No sealed forecast or evidence bits were assigned.

Run `python experiments/2026-12-10-iter183/hierarchical_policy.py`. [Full output](../../experiments/2026-12-10-iter183/output-policies.txt).
