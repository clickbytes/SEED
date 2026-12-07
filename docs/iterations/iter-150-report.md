# Iteration 150 report (2026-12-07): the 2009 Higgs-mass prediction of asymptotic safety, scored today

Plan: [`iter-150.md`](iter-150.md), committed before the run (commit 4a46312). Script and output: `experiments/2026-12-07-iter150/sw150.py`, `output-sw150.txt`. Probe 189. Lead 43. Review 149, first step.

- **SW-G0 met**: at the 2009 inputs (m_t 171.3, α_s 0.1176) the instrument gives M_h = 126.22 GeV for λ(k_tr = 1e19 GeV) = 0, against 126.5 ± 2.2 from their eq. 12.
- **The 2009 prediction as written**: 126.5 ± 2.2 GeV, measured 125.20 ± 0.11 from 2012: **0.59 σ, it came true at the precision it stated.** It is the only prediction met in this repository's records that was written before the number was measured.
- **The same condition at today's inputs** (α_s 0.1180, full matching, three loops):

| top mass | M_h* for λ(k_tr) = 0 | T against 125.20 |
|---|---:|---:|
| A 172.57 ± 0.29 (MC, scheme 0.5) | 128.54 ± 1.59 GeV | 2.10 |
| B 172.52 ± 0.33 (MC, scheme 0.5) | 128.44 ± 1.62 GeV | 1.99 |
| C 172.4 ± 0.7 (pole) | 128.19 ± 1.79 GeV | **1.66** |

The error is mostly the top mass (dM_h*/dM_t = 2.11; 1.4 to 1.6 GeV of the 1.6 to 1.8), then α_s (0.76 GeV); matching 0.15 and 0.18, M_W 0.002. Their eq. 12 evaluated at today's inputs gives 128.3 to 128.7, within 0.15 GeV of the instrument. **Reading (registered in iteration 140): alive** (one definition below 2); the T values equal those of lead 43 in iteration 146 (2.12, 2.01, 1.68) to 0.02, as they must: it is the same condition read for the other mass.
- Described: the condition placed at 1.22e19 or 2.4e18 GeV instead of 1e19 moves M_h* by less than 0.03 GeV. λ is flat there (β_λ ≈ 0), which is the second half of their condition holding by itself.

## What this says

The prediction worked in 2009 because the top mass then was 171.3 GeV. The top mass has moved up by 1.1 to 1.3 GeV and its error has shrunk four- to sevenfold; the same condition now asks for a Higgs mass 3 GeV higher than measured, at about 2 σ. The sealed prediction came true, and the mechanism behind it (λ vanishing near the Planck scale) is now under the strain of lead 43. One number decides both: the top pole mass (row E1 of the envelope: 170.97 ± 0.48 GeV).

## Limits

Not blind, not independent of lead 43. The gravitational running above k_tr is not modelled; the outcome of the test depends only on λ reaching zero near 1e19 GeV. The 2009 paper read through ar5iv by an agent. One analyst.
