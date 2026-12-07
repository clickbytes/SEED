# Iteration 143 plan (2026-12-07): seed family SEED-03, one common energy scale (do the gauge couplings meet?)

Branch plan: [`../plan-lambda.md`](../plan-lambda.md); family of [`../seed-function.md`](../seed-function.md) section 7. Committed before the run. Numbers 143 and probe 183 are provisional (see iteration 140).

## Question and statistic

Do the three gauge couplings of the Standard Model meet at one scale below the Planck scale? With the three-loop instrument of iteration 134 (`rge134.py`, started from the values at 173.34 GeV of Buttazzo et al.), define a_i = 1/α_i = 4π/g_i² with g1 in SU(5) normalisation, and D(μ) = (max a_i - min a_i) / mean a_i. Statistic: D_min = min of D over 1e3 GeV ≤ μ ≤ 1.22e19 GeV (grid of 400 log steps), and the scale where it is reached.

## Control

**U-G0.** The same statistic computed with the one-loop MSSM coefficients (b1 = 33/5, b2 = 1, b3 = -3), started from the same values at M_Z-like scale 173.34 GeV with the SM running up to 1 TeV and MSSM running above, must give D_min below 0.01 at a scale between 1e15 and 1e17 GeV (the textbook supersymmetric unification at about 2e16). If not, the statistic or the start is wrong and nothing is read.

## Gate and reading fixed in advance

**U-G1.** SM: D_min < 0.01 below M_Pl → the couplings meet (SEED-03 alive as a statement about the Standard Model); D_min ≥ 0.01 → they do not meet, SEED-03 is not supported by the Standard Model alone and needs new particles between the weak and the Planck scale, which adds inputs. Described: the three pairwise crossing scales. No null is needed: the statement is a property of three curves, not a search.

## Limits

One loop in the MSSM control (SUSY threshold at 1 TeV, a choice); no threshold corrections at high scales; SU(5) normalisation of g1 assumed; one analyst.
