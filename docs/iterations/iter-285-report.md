# Iteration 285 · light-mass backreaction beyond frozen Yukawa

Status: complete

All nine event-aware roots pass the endpoint-residual checks. Independent seesaw conversion reproduces every heavy mass to relative tolerance (10^{-12}). The deviations below compare full RG refits against converting the 0.05 eV solution with its Yukawa held fixed.

| Endpoint | Heavy mass change relative to frozen-(y_N) at 0.04 eV | At 0.06 eV | Finite log heavy-mass response across 0.04–0.06 eV |
|---|---:|---:|---:|
| Reduced Planck | +0.51488% | −0.42013% | −1.023049 |
| (M_{Pl}/√2) | +0.24539% | −0.20120% | −1.011012 |
| (M_{Pl}) | +0.22295% | −0.18289% | −1.010007 |

The reduced endpoint has the greatest Yukawa backreaction, with a +0.25711% Yukawa change at 0.04 eV. The largest portal change in the set is −0.06461% at the full Planck endpoint and 0.04 eV. The leading dependence remains the inverse light mass in the seesaw relation. The RG solution changes its Yukawa as the heavy threshold moves, making the result slightly steeper than inverse scaling. This event-aware finite diagnostic holds the remaining physics fixed and supplies no independent mass constraint.

Reproduce with `python experiments/2026-12-11-iter285/light_mass.py`. [Full output](../../experiments/2026-12-11-iter285/output-light-mass.txt).
