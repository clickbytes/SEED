# Iteration 22 plan (2026-12-06): robustness of the free-shift results

Branch `iter-22`. Rules written before the run. No primary table of K-alpha energies was reachable quickly (Wikipedia's Moseley, K-alpha and characteristic X-ray pages carry none), so the values stay flagged as recalled.

| Node | Rule | Gate |
|---|---|---|
| 22J1 | leave-one-out on the 19 Moseley points: refit (s, p) 19 times; report the range of p and s | stable if p stays within 2.04..2.10 for all 19 fits |
| 22J2 | Kepler: profile rms against p at s = 0 and the best s for each p, with the rounding noise of 3-significant-digit periods | the minimum is at p = 1.5 within 0.02, and rms(p = 1.5) <= 3x the rounding noise |
