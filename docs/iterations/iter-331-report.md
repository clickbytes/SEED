# Iteration 331 · equal-sign scale checks in two finite phase bands

Status: complete

The two phase bands require different conclusions.

| Phase band | Refined roots (−,−), (+,+) | Scalar atmospheric hits | Interval result |
|---|---:|---:|---|
| [254.9°,255.1°] | 94, 94 | 0 | budget reached, 20 unresolved work-list boxes |
| [256.25°,257.5°] | 245, 245 | 47 (+,+), none (−,−) | bypassed after positive controls disproved exclusion |

In the narrow band the continuous outward run visited 120,000 boxes, pruning 3,663 leaves by the solar gate and 56,329 leaves by mass intersection. Twenty queued boxes remain, including phase quarters not reached by the depth-first traversal. The absence of sampled hits does not extend the exact-255° certificate from 319 to this band.

The wider band's verified kinematic counterexamples all use the (+,+) intrinsic signs. Thirty-nine of the 47 are inside both rounded scalar atmospheric intervals. For example, at 256.25° the ratio 0.029, reactor sine-squared 0.02135, atmospheric sine-squared 0.47885016256 and solar sine-squared 0.29859624206 give common mass 3 meV at splitting 0.00246614375233 eV². The standalone Takagi replay recovers 3 meV for both alignments. Their signed electron invariants agree at +0.00587281317668415. This restores a same-sign possibility in the wider kinematic domain with the stated scalar ranges. Charged and quark completion and joint experimental compatibility are separate questions.

Reproduce with `python experiments/2026-12-11-iter331/same_sign_bands.py` using Python with SciPy. [Full output](../../experiments/2026-12-11-iter331/output-phase-bands.json).
