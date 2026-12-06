# Iteration 27 plan (2026-12-06): domain-balanced corpus

Branch `iter-27`. Rules written before the run.

| Node | Rule | Gate |
|---|---|---|
| 27P1 | 200 random subsamples with 4 equations per domain (12 domains, 48 equations; 4 is the size of the smallest domain). For each: real cross-domain class count and the mean over 20 label shuffles; also the concentration ratio (distinct domains / members) real against shuffled | report the mean difference real minus shuffled for both statistics; prediction: the difference in counts is within 1 class of zero and the concentration ratio is not lower than chance by more than 1 sd (balancing removes the one-author domain imbalance) |
