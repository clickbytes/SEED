# Iteration 391 / Probe 430 — upper-phase same-sign counterexamples

Status: complete

The continuous `(+,+)` exclusion cannot be extended to `[257.5°,260.2°]` under the same scalar and angular assumptions. The screen located a counterexample at phase `260.2°` and then independently replayed a strictly interior one at `260.15°` with `r=.0302`, `s13²=.02140`, `s23²=.4783833308921`, `s12²=.3081204876372`, `Δm²3ℓ=.00246159276967 eV²` and `Δm²21=.0000743401016440 eV²`. Both independently recomputed masses are `3.0000000000000004 meV`. The solar margin at this interior point is `5.40101644e−7 eV²`. Both points satisfy the atmospheric intersection, JUNO solar window and original reactor range, with a zero lightest mass.

The primary numerical scan found 975 roots, 435 inside both atmospheric intervals. The follow-up scan at interior phases and reactors found 260 roots, 170 inside both atmospheric intervals. These totals count candidate crossings, not independent samples or statistical weight. No full-interval exclusion was attempted after the verified counterexample, and no charged/lepton-quark claim is made. The exclusion at and below `257.5°` is unchanged.

Reproduce with `python experiments/2026-12-11-iter391/upper_phase.py` (NumPy and SciPy). [Full output](../../experiments/2026-12-11-iter391/output-upper-phase.json).
