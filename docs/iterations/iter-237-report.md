# Iteration 237 · matched midpoint interior-margin control

Status: complete

Alignment 102 reached the center in all four fitted coordinates to a maximum independently reconstructed residual of 1.56×10⁻¹¹ original target tolerances. The attained normalized minimum margin was 0.0486713 across the unit box, original gate, heavy mixing and z. The reconstructed gate was 0.9026575, heavy mixing 1.9026575 and ratio 0.02933102669.

All eight 102 angular corner tests at ±2 times the 221 phase, atmospheric and reactor tolerances retained the central mass and met the tight forward control. Largest maximum residual was 8.57×10⁻¹¹ tolerance units. Attained minimum margins ranged from 0.0461451 to 0.0511921. Two of these optimizations returned non-success, but explicit reconstruction verifies the witnesses. The corner witnesses establish attainment at those eight points.

The two alignment-120 center searches starting from 222 and 232 ended at the ratio cap, with largest residuals 4.24064 and 1.33272 in original tolerance units. The 232 witness already establishes 120 attainment inside the original joint box. Exact-center attainment in alignment 120 remains open after this local control.

Reproduce with `python experiments/2026-12-11-iter237/interior_control.py` using Python with SciPy. [Full output](../../experiments/2026-12-11-iter237/output-interior.json).
