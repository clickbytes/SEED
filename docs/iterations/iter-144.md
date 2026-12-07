# Iteration 144 plan (2026-12-07): branch Λ, step Λ0.1 closed (the bare-Higgs-mass condition of Hamada, Kawai and Oda)

Branch plan: [`../plan-lambda.md`](../plan-lambda.md). Follows iteration 141. Committed before the recorded run. Number 144 and probe 184 are provisional (see iteration 140).

## What was read (2026-12-07, arXiv 1210.2538 v8 html, eq. 14, 15, 18, 29, 30; read by a page-reading agent, the PDF equations were images)

The bare mass is not a running quantity. The condition is: the sum of the cutoff-regularised one- and two-loop corrections vanishes at cutoff M_Pl,
F1 + (I_2/I_1) F2 = 0, with I_2/I_1 = 0.005 (eq. 17), and, with their g_Y² = (3/5) G1 and the same V = λ|H|⁴ convention as `rge134.py`:
- F1 = 6λ + (3/4) g_Y² + (9/4) g_2² - 6 y_t² (this is the Veltman condition C2 of iteration 141).
- F2 = 9 y_t⁴ + y_t² (-(7/12) g_Y² + (9/4) g_2² - 16 g_3²) - (87/16) g_Y⁴ - (63/16) g_2⁴ - (15/8) g_Y² g_2² + λ(-18 y_t² + 3 g_Y² + 9 g_2²) - 12 λ².
Bare couplings are approximated by the MS-bar couplings at the cutoff (their section 3). Their result: the bare mass vanishes at M_Pl for M_t about 169.8 GeV (my own arithmetic from their eq. 30: 169.9). Not verified at the source: the 169.8 and 171.2 numbers (the agent could only reach them through a summary); eq. 21 (their RGEs) is not used here.

## Question and gates

At M_h 125.20, α_s 0.1180, find M_t such that F1 + 0.005 F2 = 0 at M_Pl (three-loop instrument of iteration 134).
- **H-G0 (instrument)**: the same bisection applied to F1 alone (Veltman) gives M_t within 0.3 GeV of the 169.25 GeV of iteration 141; and 0.005 F2 changes the critical top mass by less than 1 GeV (otherwise the formula was transcribed wrongly).
- **H-G1 (reading)**: the critical top mass lies within 1.0 GeV of their quoted 169.8 → their result reproduced. Then T = |172.57 - M_crit| / 0.76 (the budget of iteration 140, definition A) is reported; T > 3 → "the bare-mass condition is disfavoured at the measured top mass"; T ≤ 3 → "not excluded". Nothing else is read from it.

## Limits known before

The formula is transcribed from a model-assisted reading of an HTML page, not from the PDF; one analyst; the condition itself is cutoff-dependent (a naive momentum cutoff) and Hamada et al. do not claim it is more than a naturalness hint.
