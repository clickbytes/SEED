# Iteration 362 report · active gate and projector homotopy

Status: complete

Probe 401 continued the best unlike-sign same-J 360 pair with common CKM built into the inverse and separate smooth signed gate inequalities. At the exact neutrino endpoint the dominant obstruction is the 102 charged singular-value ratio \(Q=9.84938043\), below the permitted 10.25–10.91. Its low-side score is \((10.58-Q)/0.33=2.21399870\). Both heavy ratios also exceed two there, with normalized scores 1.11272 and 1.16176. Removing only the charged-ratio term from that endpoint would not make it feasible.

| Allowed real and imaginary projector deviations | Attained joint score | Dominant or co-active components |
|---:|---:|---|
| 0 | 2.213999 | 102 charged ratio |
| 0.0001 | 2.185158 | 102 charged ratio |
| 0.001 | 1.933900 | 102 charged ratio |
| 0.002 | 1.670946 | 102 charged ratio |
| 0.004 | 1.233758 | 102 charged ratio, 120 reactor |
| 0.008 | 1.061270 | 102 charged ratio, 120 reactor and heavy |

All nine steps passed direct common CKM and the stated projector-deviation checks. None reached original joint score ≤1 and only the zero-deviation step retained exact neutrino predictions. At the largest tolerance the phases shifted by −1.274° and −2.357° and the two mass predictions by +0.0329 and −0.1345 meV. Thus even the lowest score shown is a relaxed-projector result, not a witness at 317. The continuation identifies the active trade-off in this basin but does not certify a global lower bound. No independent evidence increment.

Reproduce with `python experiments/2026-12-11-iter362/projector_homotopy.py`. [Full output](../../experiments/2026-12-11-iter362/output-projector-homotopy.txt).
