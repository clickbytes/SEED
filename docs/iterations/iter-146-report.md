# Iteration 146 report (2026-12-07): the critical top mass with the full matching

Plan: [`iter-146.md`](iter-146.md), committed before the run (commit 3890972). Script and output: `experiments/2026-12-07-iter146/match146.py`, `output-match146.txt`. Probe 186. Lead 43.

## Instrument (M-G0)

Running started at μ = M_t with the fits of Buttazzo et al. (eq. 55 to 60). At the reference point λ(M_Pl) = -0.01436 (paper -0.0143); the critical top mass at the reference inputs is 171.11 GeV against 171.17 from their eq. 61. **Met.**

## Result

| quantity | value |
|---|---|
| critical top mass (M_h 125.20, α_s 0.1180, M_W 80.3692) | **170.97 GeV** (eq. 61 at the same inputs: 171.04) |
| matching: λ(M_t) ± 0.0003, y_t(M_t) ± 0.0005 | 0.070, 0.087 → x_m = 0.11 GeV |
| inputs: α_s ± 0.0009, M_h ± 0.11, M_W ± 0.0133 | 0.357, 0.053, 0.001 → x_in = 0.36 GeV |
| non-perturbative (Buttazzo et al. table 2) | 0.3 GeV |
| **prediction for the watch list** | **M_t(pole) = 170.97 ± 0.48 GeV** |

**M-G1: the shift from 170.81 is +0.16 GeV, within 0.3: the numbers of iterations 134 to 145 stand**; the tree-level scaling was biased by about half the error it was given. The error of the prediction is now stated from its parts: the largest is α_s (0.36 GeV), not the matching (0.11 GeV).

T with the new budget (registered reading of iteration 140): A PDG direct 172.57 ± 0.29: **2.12**; B ATLAS+CMS 172.52 ± 0.33: **2.01**; C cross-section 172.4 ± 0.7: **1.68**. Lead 43 stays **alive** under the registered reading (one definition below 2); it moved towards the measurement by about 0.2 σ.

## What would decide it

The prediction is 170.97 ± 0.48 GeV. A pole-mass determination with an error of 0.1 to 0.2 GeV (a threshold scan of top pairs at an electron-positron collider) decides it in either direction; a better α_s (the largest part of the error) sharpens the prediction itself.

## Limits

Not blind. Equations read from the arXiv HTML rendering by an agent, not from the printed PDF. Linear fits around the reference point. No four-loop running. One analyst.
