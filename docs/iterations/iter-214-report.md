# Iteration 214 — Common Majorana mass at exact matching

Status: complete

The preregistered 3.000 meV target is reproduced in both CSD2 alignments at exact zero mismatch and independently reconstructed using the Takagi and gate controls from 204. In the lower CP half the 102 witness gives 2.999999575 meV (gate 0.91647), and the 120 witness gives 3.000000645 meV (gate 0.82386). Both satisfy the registered 10⁻⁶ meV tolerance. In the upper half 120 also satisfies it, while 102 is 1.79 × 10⁻⁶ meV from the target and misses the tolerance. The separate audit also reproduces the exact-zero counterexamples to the earlier Majorana mass ranges in 211.

Reproduce with `python experiments/2026-12-11-iter214/common_mass_target.py`. [Full output](../../experiments/2026-12-11-iter214/common-target-results.json).

Reproduce the independent checks of the earlier extrema with `python experiments/2026-12-11-iter214/independent_extrema_audit.py`. [Extrema audit](../../experiments/2026-12-11-iter214/independent-extrema-results.json).
