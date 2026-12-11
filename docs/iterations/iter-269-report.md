# Iteration 269 · common-input separation over finite angular tolerances

Status: complete

The common-input mass separation is certified through the **full original angular and phase half-widths**. Across every shared splitting ratio and every shared E17-compatible angle tuple in the box, the alignment-102 and alignment-120 kinematic masses differ by at least 0.01839807472689 meV. The angles and folded Dirac phase are shared, as are the splitting ratio and normalization. All possible relative signs of α and raw Dirac phase were compared. Independent charged-sector constraints can shrink these sets.

| Fraction of original widths | Uniform lower absolute mass gap (meV) |
|---|---:|
| 1/4 | 0.03842896132109 |
| 1/2 | 0.03172870141840 |
| 1 | 0.01839807472689 |

At full width, outward enclosures for 102 minus 120 are [−0.644854543, −0.536275418] for (equal, equal), [−1.159884379, −1.049765525] for (equal, opposite), [+0.018398074, +0.105159828] for (opposite, equal), and [−0.490659143, −0.414329121] for (opposite, opposite). Thus each pairing stays away from zero. The excluded 102 root still has cosα below −5.637 throughout the box.

The calculation combines eight angular subboxes with 1,024 closed ratio cells per subbox. It uses outward-rounded interval arithmetic and the monotone E17 solar contraction of 253. All 16 fixed-angle difference controls agree with the independent 266 Takagi reconstructions. The restriction to common inputs is essential. Allowing each alignment to choose its own angles or splitting ratio is a different test, consistent with the earlier separately fitted overlapping mass windows.

Reproduce with `python experiments/2026-12-11-iter269/common_angles.py`. [Full output](../../experiments/2026-12-11-iter269/output-common-angles.txt).
