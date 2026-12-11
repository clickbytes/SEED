# Iteration 434 report · centered exclusions at phase 256.25°

Status: complete

Probe 473 reapplied the outward centered chart filter to three selected classes at the distinct 325 crossing. Both alignments, both orientations and the original compact chart were retained. Six separately verified 325 exact-target points passed all control checks. The output preserves restartable path codes at depth 14 and 17.

| Operator | Depth-14 counts in 102+, 102−, 120+, 120− | Depth-17 counts |
|---|---:|---:|
| \((9/2,2,1)\) | 280, 286, 226, 227 | 0, 0, 0, 0 |
| \((9/2,3,2/3)\) | 639, 643, 588, 586 | 312, 327, 132, 132 |
| \((3,9/2,1/6)\) | 524, 517, 498, 494 | 998, 961, 835, 797 |

The first alternate closed in all four charts by depth 15, providing a fresh exclusion at the new target. The second remains unresolved at this tested resolution. These statements are scoped to this fixed target, the same original compact physical chart and the padded current-projector inputs. An exclusion proved for 317 does not automatically transfer to the second target, and only the three stated classes received this interval test. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter434/centered_alternate_target.py`. [Full output](../../experiments/2026-12-11-iter434/output-centered-alternate-target.txt).
