# Iteration 378 report · eliminate a redundant interval coordinate

Status: complete

Probe 417 tested the second 317 target using a three-coordinate chart \((y,z,t)\), with \(t=r_d/Q\), rather than separately subdividing \(Q\) and \(r_d\) as in 370. The charged Gram and its positive-factor inverse depend on those two ratios only through \(t\). For any physical point in a new interval box, its actual \(r_d\) must lie in the original range intersected with \([Q_{min}t_{min},Q_{max}t_{max}]\). Propagating this superset through the existing outward interval tests preserves the necessity of each rejection. The subdivision limit remained 14.

| Operator | Alignment | 370 terminal boxes, both orientations | Reduced chart terminal boxes, both orientations |
|---|---:|---:|---:|
| \((9/2,3,2/3)\) | 102 | 2659–2681 | 1876–1904 |
| \((9/2,3,2/3)\) | 120 | 2795–2830 | 1987–2012 |
| \((3,9/2,1/6)\) | 102 | 1551–1558 | 918–929 |
| \((3,9/2,1/6)\) | 120 | 1558–1564 | 933–943 |

All six verified archived controls still satisfy the necessary interval tests at their independently replayed coordinates, including CKM. The smaller terminal counts are useful for computation but do not compare physical volumes across different parametrizations. Neither operator has a complete exclusion in this reduced test. The next contraction is to recover an interval for \(r_d\) from the reconstructed down trace/determinant before intersecting it with this \(Q\)-induced range. The scope remains the original chart, padded inputs and fixed known projector branches. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter378/eliminated_chart.py`. [Full output](../../experiments/2026-12-11-iter378/output-eliminated-chart.txt).
