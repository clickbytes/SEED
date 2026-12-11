# Iteration 387 report · equal-budget interval allocation

Status: complete

Probe 426 compared split policies for the strongest unresolved alternate \((9/2,3,2/3)\) at the second exact 317 target. Both policies started from the same interval and used the same interval tests. The adaptive policy split the coordinate with the greatest relative interval width and retained all boxes it could not split within budget. Each run used exactly the same number of box evaluations as its fixed-depth 385 comparator.

| Alignment | Orientation | Box evaluations per policy | Fixed terminal boxes | Adaptive terminal boxes |
|---|---:|---:|---:|---:|
| 102 | + | 5,495 | 1,475 | 1,606 |
| 102 | − | 5,487 | 1,488 | 1,607 |
| 120 | + | 5,447 | 1,412 | 1,524 |
| 120 | − | 5,423 | 1,399 | 1,509 |

Relative-width allocation left 472 more boxes overall, about 8.2% more, and did not close any chart. Relative geometric width was not a useful proxy for the sensitivity of the interval constraints in this case. In particular, few adaptive boxes were rejected solely by the down-ratio contraction. This comparison licenses retaining the 385 allocation over this heuristic, not inferring that the alternate is allowed or excluded. The original fixed chart, projector and input-enclosure scope remains unchanged. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter387/adaptive_cover.py`. [Full output](../../experiments/2026-12-11-iter387/output-adaptive-cover.txt).
