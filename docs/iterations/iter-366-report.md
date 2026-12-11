# Iteration 366 report · finite operator coverage at exact 317

Status: complete

Probe 405 evaluated all 29 scale-equivalence classes from the finite 185 catalogue at the second exact 317 target. Both alignments, all four up-sign pairs and both strict orientations gave 464 charts. Each received the same 128 seeded points and six original anchors, for 62,176 evaluations. The best ranked chart per operator and alignment received a local refinement, for 58 refinements with independent replay.

All 16 coarse gate passes and both verified refined endpoints used \((3,9/2,1/6)\). The two verified gates were 0.9795422 (102) and 0.9944794 (120). No other operator supplied a replay-verified exact-neutrino anchor in this finite run. Consequently no cross-operator common-CKM inverse was run. The lowest attempted alternate scores used \((9/2,3,2/3)\), with 1.4092 for 102 and 1.4877 for 120, but both had invalid chart margins and non-success solver status. These scores are not feasible alternatives or lower bounds.

The next useful filter is to intersect the required charged projector with the allowed down-chart range by operator before ranking sampled points. This separates analytically excluded chart regions from search misses. Only alternate survivors that independently replay the exact neutrino target can enter a cross-operator common-CKM inverse. The scope here is a finite discrete catalogue and a finite search of each continuous chart, not exclusion of the alternate classes. No independent evidence increment.

Reproduce with `python experiments/2026-12-11-iter366/operator_coverage.py`. [Full output](../../experiments/2026-12-11-iter366/output-operator-coverage.txt).
