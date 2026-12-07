# Iteration 140 report (2026-12-07): branch Λ, steps Λ1 to Λ3

Plan: [`iter-140.md`](iter-140.md), committed before the recorded run (commit 6da5a50). Branch plan: [`../plan-lambda.md`](../plan-lambda.md). Script and output: `experiments/2026-12-07-iter140/lambda140.py`, `output-lambda140.txt`. Probe 180 (provisional id), lead 43. Question of the owner: is "λ as the main parameter" possible?

## Instrument (L-G0)

(a) RC-G0 re-run: g1 0.6154, g2 0.5055, g3 0.4873, y_t 0.3825, λ -0.0144 at M_Pl against the paper (0.6154, 0.5055, 0.4873, 0.3825, -0.0143): met. (b) The top mass that makes λ(M_Pl) = 0 at M_h 125.20 and α_s 0.1180 is 170.81 GeV against 171.0: met. **The first run failed (b)** (it returned 200 GeV): the bisection moved the wrong way, because a larger top mass lowers λ(M_Pl). The gate caught a code error before any statistic was read; the script was corrected, and the whole output was rerun (also in `negatives.md`).

## Λ1: who sets whom (H-Λ0)

Response of the couplings at M_Pl to +1% of each coupling at M_t, three loops (percent):

| at M_Pl \ +1% at M_t | g1 | g2 | g3 | y_t | λ |
|---|---:|---:|---:|---:|---:|
| g1 | +1.79 | 0 | 0 | 0 | 0 |
| g2 | 0 | +0.61 | 0 | 0 | 0 |
| g3 | 0 | 0 | +0.17 | 0 | 0 |
| y_t | -0.20 | -0.39 | -1.68 | +2.15 | -0.001 |
| λ (relative to \|λ(M_Pl)\|) | +5.6 | +15.0 | +47.1 | **-99.6** | +16.9 |

The λ column is zero in the gauge rows to three digits and -0.001 in the y_t row; the λ row is large in every other column. **L1-G1 met**: λ(M_t) set to 0 moves g1, g2, g3 at M_Pl by 1e-4 %, 1e-4 %, 0 % (y_t by 0.13 %). Controls: the y_t column acting on λ is 99.6 (the instrument is not blind); a planted term 5 K λ g3² in the g3 beta function gives a 3.7 % change of g3 under the same removal test (detected). **H-Λ0 is not supported**: the Higgs quartic is the most dependent of the five couplings, not the least. Not blind.

## Λ2: the full budget of λ(M_Pl) = 0 (H-Λ1)

Critical top mass **170.81 GeV**; α_s ±0.0009 shifts it by 0.38 GeV, M_h ±0.11 by 0.06 GeV; at the reduced Planck mass 170.79 GeV.

| definition | measured | total σ (exp, scheme, theory 0.3, α_s, M_h) | T | T at reduced Planck mass |
|---|---|---:|---:|---:|
| A PDG direct (Monte Carlo) average | 172.57 ± 0.29 | 0.76 | 2.32 | 2.36 |
| B ATLAS+CMS combination (Monte Carlo) | 172.52 ± 0.33 | 0.77 | 2.21 | 2.24 |
| C PDG cross-section value (pole) | 172.4 ± 0.7 | 0.85 | **1.86** | 1.89 |

**L2-G1, read as registered: H-Λ1 alive** (T < 2 for one definition). Honest reading: the verdict sits on one number. Definitions B and C come from a search summary of Steudtner (arXiv 2412.09241) and are not read at the source; the scheme uncertainty 0.5 GeV for Monte Carlo masses and the matching uncertainty 0.3 GeV are choices; dropping either choice moves T across 2 for C. In iteration 134 the same condition was 6.1 sigma away with the experimental error alone; the budget, not the physics, moved it to about 2 sigma. The hypothesis is neither confirmed nor strained beyond what the budget can bear. Prediction recorded for the watch list: the top pole mass is 170.8 ± 0.5 GeV if λ(M_Pl) = 0 (0.5 from the budget without the measurement error).

## Λ3: the strong form (H-Λ2)

The doubly critical point is at M_t = 174.25 GeV, M_h = 131.97 GeV (grid 110 to 150 GeV, not at the edge). The measured M_h is 6.77 GeV lower; α_s moves the predicted M_h by 0.39 GeV; with the assumed 1.5 GeV theory uncertainty the ratio is 4.4. **L3-G1 met: H-Λ2 is excluded as registered.** Froggatt and Nielsen's 135 ± 9 GeV is 1.1 sigma from the measured Higgs mass, which is why their claim looked good in 1995.

## Λ5 (closed by citation, the default of the plan)

No run. The published reductions of the Standard Model couplings (Kubo, Sibold and Zimmermann 1985: M_H 61, M_t 81 GeV; refinement 1991: 64.5 and 98.6 GeV; Tracas et al. 2011: λ tied to α1, M_H about 155 GeV; Ananthanarayan and Pasupathy 2001: 148 to 154 GeV) all miss 125 GeV. In all of them the primary coupling is α_s, not λ (Sibold et al., arXiv 1411.7155, section 3, read). H-Λ4 is closed for the Standard Model by citation; it reopens only with a published reduction in an extended model whose masses fit.

## What this says for the owner's question

- **λ as the seed that generates the rest (H-Λ0, H-Λ4):** not possible in the Standard Model. The running does not let λ drive the other couplings, and every reduction in the literature puts another coupling in front.
- **λ as an output (H-Λ1):** possible, with one prediction (top pole mass 170.8 GeV) that the present budget cannot reject (1.9 to 2.3 sigma) and a future precision measurement can. It removes one of 28 inputs, 10 to 12 of 263 bits. The strong form (also β = 0) is excluded at 4.4 sigma.
- **Seed, in the sense of docs/seed-function.md:** nothing here supports identifying the seed with λ_H. At most λ_H(M_Pl) = 0 is one boundary condition among the inputs.

## Limits

Not blind (the structure of the running was known; near-criticality was known). One analyst, one implementation; matching away from the reference point is tree-level scaled; two of three top-mass inputs and both theory uncertainties are not read at the source; numbers (iteration 140, probe 180) are provisional against the other session. Not done: Λ0.1 (full reading), Λ4 (several conditions at one scale; needs the owner's opening), Λ6 (figure and synthesis).

**Update, same day (iteration 141):** the inputs of definitions B and C were read at the source (Steudtner table 1: 172.52 ± 0.33 and 172.4 ± 0.7, thresholds for absolute stability 171.10 GeV); the 0.3 GeV used as "matching theory" is the non-perturbative uncertainty of Buttazzo et al. (table 2). Eq. 61 of Buttazzo et al. gives 171.04 GeV for the critical top mass at these inputs, against 170.81 here. No number of this report changes.
