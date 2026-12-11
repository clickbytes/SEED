# Iteration 287 · common interior slack at the reflected crossing

Status: complete

At the fixed 277 ratio and intrinsic neutrino phase, both 120 searches obtain independently reconstructed positive slack, but the best value 0.0000674260 falls below the predeclared 0.0001 verification threshold. Mass, reactor angle, gate and heavy ratio are the limiting groups at that point.

The separately registered nearby-ratio and intrinsic-phase check produces a verified common slack of 0.000293751244, or about 0.02938% of each normalized limit, at zero mismatch. Its ratio is 0.02959908008546, mass 2.999000293751 meV, delta 255.767323635°, gate 0.999706248752, and heavy mixing ratio 1.999412497505. The ratio has moved up by 0.00002 from the fixed crossing. The independent physical audit and original inverse-chart replay agree, with chart residuals below 7.2×10⁻¹⁵.

The tight groups in the nearby-ratio run are mass, atmospheric and reactor angles, gate and heavy ratio. Within the gate only the Cabibbo mixing modulus, down-mass ratio and CKM unitarity angle alpha lie within 10⁻⁵ of the active slack. This is a finite-tolerance witness, with a much smaller common margin than the 120 interior witness for the original phase box. It neither asserts equality at the exact common angles nor certifies a maximum across the model space.

Reproduce with `python experiments/2026-12-11-iter287/reflected_margin.py`. [Full output](../../experiments/2026-12-11-iter287/output-margin.txt). Add `--move` for the [nearby-ratio check](../../experiments/2026-12-11-iter287/output-moving-margin.txt).
