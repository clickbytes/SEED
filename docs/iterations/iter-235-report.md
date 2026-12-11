# Iteration 235 · common tolerance buffer

Status: complete

All ten deterministic starts give a reconstructed angle/phase slack greater than zero. The best common fractional slack attained is 0.107654680, or 10.77% of each tolerance. Mass is 2.999000009992 meV, essentially at the lower target edge, and the splitting ratio is at its upper edge to numerical precision.

The measurable-margin control gives 0.062641847 of common angular slack, a mass of 2.999100000 meV with a 0.000100000 meV margin, and splitting ratio 0.030799 with a 0.000001 margin to its upper edge. Its heavy mixing ratio is 1.979280 and gate 0.831525. All ten control points have verified positive slack. The best forward checks show that feasibility survives simultaneous inward shifts along these coordinates. SLSQP termination at the top points does not certify local or global optimality.

Reproduce with `python experiments/2026-12-11-iter235/interior.py`. [Full output](../../experiments/2026-12-11-iter235/output-interior.txt). Add `--balanced` for the [measurable-margin control](../../experiments/2026-12-11-iter235/output-balanced.txt).
