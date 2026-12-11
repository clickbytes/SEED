# Iteration 230 · fixed-phase counterfactual

Status: complete

Holding the folded phase of the 222 alignment-120 point at 86.079851°, and setting the angles to the exact 221 target, the smallest splitting ratio that gives 2.999 meV is 0.030874804. This is 0.000074804 above the original 0.0308 cap. The exact 3.000 meV target requires 0.030899539. The script also checks the point's own angles and reconstructs every target mass from the inverted ratio.

The calculation isolates the effect of the splitting ratio at fixed phase. A different solution may co-vary its phase with the ratio, and the original bounds are retained in the numerical profiles.

Reproduce with `python experiments/2026-12-11-iter230/ratio_needed.py`. [Full output](../../experiments/2026-12-11-iter230/output-ratio.txt).
