# Iteration 336 · nonlinear portal contacts at the scalar faces

Status: complete

At common heavy mass (4.073467×10^{13}) GeV, all six face-contact roots reproduce the natural heavy threshold and both endpoint equations. Separate forward refits return each portal and heavy mass. The largest absolute endpoint residual in the direct checks is (5.10×10^{-16}).

| Log light-mass offset | Log portal at lower scalar face −0.05 | Log portal at upper scalar face +0.05 | Log cutoff at lower / upper face |
|---:|---:|---:|---:|
| −0.002 | −0.000741241 | +0.000484456 | −0.006707884 / −0.006311999 |
| 0 | −0.000614963 | +0.000610759 | −0.000197695 / +0.000198568 |
| +0.002 | −0.000488156 | +0.000737592 | +0.006340188 / +0.006736831 |

The largest absolute nonlinear correction to the linearized portal contacts is (2.11×10^{-6}). The old log portal corners ±0.001 from 328 sit beyond the respective lower and upper scalar-face contacts at both nonzero light-mass offsets. The directly fitted face points explain the location of the narrow-domain misses on the explored branch and quantify how the portal contacts move with light mass. They do not prove that the branch has a monotonic image between all tested points or exclude distant roots.

Reproduce with `python experiments/2026-12-11-iter336/face_contacts.py`. [Full output](../../experiments/2026-12-11-iter336/output-contacts.txt).
