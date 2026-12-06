# Iteration 21 plan (2026-12-06): audit of the iteration-16 claim that s and p are degenerate

Branch `iter-21`. Rules written before the run.

| Node | Rule | Gate |
|---|---|---|
| 21H4 | profile: for p in [1.8, 2.3] step 0.02, the best shift s and the rms of the log residual; compare with the rounding noise of 4-significant-digit data (half a unit in the last digit, relative, per point; its rms over the 19 points) | if rms(p = 2) is more than 3x the rounding noise, "degenerate" in iteration 16 was wrong and is retracted; if within 3x, the claim stands |
