# Iteration 215 — Joint phase and mass target

Status: complete

Both CSD2 alignments attain the fixed target pair (3.000 meV, 105.0°) at exact zero mismatch, within the preregistered tolerances of 0.001 meV and 0.1°. Both satisfy the original gate. An independent forward calculation confirms each point.

| Alignment | Gate | Effective mass | Lepton CP phase |
|---|---:|---:|---:|
| 102 | 0.7614357372 | 3.000020775 meV | 105.000515° |
| 120 | 0.8750622507 | 2.999986599 meV | 105.001733° |

This is a numerical degeneracy of these two observables in the stated model, not identity of the complete observables.

Reproduce with `python experiments/2026-12-11-iter215/joint_target.py`. [Full output](../../experiments/2026-12-11-iter215/results.json).
