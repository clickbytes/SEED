# Iteration 242 · effective matching phase at the exact 120 midpoint

Status: complete

Neither of the four minimum-absolute-phase attempts in the two signed intervals produced a verified exact central mass and angles. The smallest attained sufficient |η| is therefore undetermined. The two fixed η=0 controls independently reproduce the central angles and reach 2.996365842600 meV with gates 0.983528 and 0.953942.

The bounded free-phase mass diagnostic, initialized with those two controls, independently verifies the same attained mass in both cases within 10⁻¹² meV. The optimizer kept |η| below 4×10⁻⁸° and both runs terminated without an optimality certificate. Numerically unconverged points closer to 3.000 meV in the first search fail the angle test. These results apply to the given starts and model and leave larger changes, other trajectories and global existence open.

Reproduce with `python experiments/2026-12-11-iter242/mismatch.py`. [Full output](../../experiments/2026-12-11-iter242/output-mismatch.txt). After regenerating that output, use `--mass` to reproduce the [mass diagnostic](../../experiments/2026-12-11-iter242/output-mass-diagnostic.txt).
