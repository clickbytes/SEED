# Iteration 236 · angular tolerance ladder around the 120 witness

Status: complete

| Multiplier of the four original angular tolerances | Independently verified attained mass (meV) |
|---:|---:|
| 1 | 2.99931780924 |
| 0.75 | 2.99857980538 |
| 0.50 | 2.99784180964 |
| 0.25 | 2.99710382203 |
| 0 (central angles) | 2.99636584260 |

These are attained points along one bounded continuation. The central-angle reconstruction agrees with the exact angle targets to within 1.7×10⁻¹¹ of their original normalized widths. The attained mass changes by about 0.000738 meV for each quarter of the original widths over this ladder.

A separate optimization from the 232 witness attained 2.999999999999833 meV at a common width multiplier of 1.23109079577. The atmospheric, reactor and solar residuals are approximately −1.23109, +1.23109 and +1.23109 in their original widths. The phase residual is −0.237269. The gate is 0.91588670, heavy mixing is 1.92301624, and the splitting ratio remains at its upper endpoint within numerical precision. The other start returned a marginally smaller reported multiplier but failed independent verification at that width.

The verified 23.1% expansion suffices to attain the central mass from this branch. It supplies no global lower bound on expansion. Several SLSQP runs, including the verified expanded witness, reported a non-success status. The report uses only independently reconstructed feasibility and makes no optimality claim.

This local refinement uses SciPy 1.18.1 in the system Python. Reproduce with `python experiments/2026-12-11-iter236/tolerance_ladder.py`. [Full output](../../experiments/2026-12-11-iter236/output-ladder.txt).
