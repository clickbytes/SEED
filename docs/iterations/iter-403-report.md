# Iteration 403 report · exact restart of selected centered covers

Status: complete

Probe 442 deterministically rebuilt the 401 centered covers for two selected operator classes at depth 14, reproduced every archived survivor count, and verified bitwise equality when reconstructing their box endpoints from serialized paths. It then extended only those surviving boxes to depth 17, retaining all original outward tests and input enclosures.

| Operator | Alignment | Orientation | Survivors at depth 14 → 15 → 16 → 17 |
|---|---:|---:|---:|
| \((9/2,3,2/3)\) | 102 | + | 630 → 228 → 357 → 284 |
| \((9/2,3,2/3)\) | 102 | − | 636 → 228 → 357 → 300 |
| \((9/2,3,2/3)\) | 120 | + | 570 → 129 → 187 → 96 |
| \((9/2,3,2/3)\) | 120 | − | 568 → 129 → 187 → 96 |
| \((3,1/6,6)\) | 102 | + | 14 → 0 → 0 → 0 |
| \((3,1/6,6)\) | 102 | − | 11 → 0 → 0 → 0 |
| \((3,1/6,6)\) | 120 | + | 1 → 0 → 0 → 0 |
| \((3,1/6,6)\) | 120 | − | 0 → 0 → 0 → 0 |

The second operator is now excluded in all four archived charts, bringing the fixed-crossing total to **21 of 29 excluded**, with eight classes unresolved. The strongest alternate still has 776 boxes combined. Its union of coordinate projections is approximately \(y\in[0.36109375,0.42000000]\), \(z\in[0.186640625,0.19796875]\) and \(t\in[0.004759761,0.005068426]\). These hulls are not necessarily occupied throughout. The output supplies all exact depth-14 and depth-17 paths and separate projection bounds for each chart. To reconstruct a box, use the stored root and cyclic split schedule, read exactly the stated number of binary digits from most to least significant, pad with leading zeros, and choose the lower half for zero or upper half for one. Counts can increase under subdivision even while the covered volume decreases. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter403/restart_centered_cover.py`. [Full output](../../experiments/2026-12-11-iter403/output-restart-cover.txt).
