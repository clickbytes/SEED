# Iteration 141 plan (2026-12-07): branch Λ, steps Λ0.1 and Λ4 (do independent Planck-scale conditions pick the same point?)

Branch plan: [`../plan-lambda.md`](../plan-lambda.md). Follows iteration 140 ([report](iter-140-report.md)). Committed before the recorded run. Numbers 141 and probe 181 are provisional (see iteration 140). The owner's goal of 2026-12-07 ("iteruj wszystko ... sprawdz w pelni czy lambda i seed sa mozliwe") is taken as opening step Λ4 against the stopping rule of the report; this is stated here so that the opening is on record.

## Λ0.1: what was read at the source on 2026-12-07 (changes to the plan-lambda table)

- Holthausen, Lim and Lindner 2012 (arXiv 1112.2415, pages 1 to 6 read as images): five boundary conditions at M_Pl, with their own band for each in the (M_t, M_h) plane (their Fig. 2): (1) λ = 0, (2) the Veltman condition Str M² = 0 (eq. 2, 3), (3) β_λ = 0, (4) λ = π (triviality, already excluded by LHC), (5) vanishing anomalous dimension of the Higgs mass parameter, γ_m = 0. They state that "most of the Higgs masses given by different conditions tend to overlap in the vicinity of the best determined value of the top mass" and that a random λ(M_Pl) in [0, π] favours M_H above 150 GeV (their Fig. 3 and 4). So prior art already holds a version of the question of iteration 134 (random λ at M_Pl) and the list of conditions for this step.
- Hamada, Kawai and Oda 2013 (arXiv 1210.2538, read by a page-reading agent): λ(M_Pl) = 0 for M_t = 171.2 GeV (their eq. 27, at α_s 0.1184 and M_h 125.7); the bare Higgs mass vanishes at M_Pl for M_t = 169.8 GeV; they state that no parameter set within two sigma (M_t = 173.3 ± 2.8) makes both vanish at M_Pl.
- Buttazzo et al. 2013 (arXiv 1307.3536 eq. 61): λ(M_Pl) = -0.0143 - 0.0066 (M_t - 173.34) + 0.0018 (α_3 - 0.1184)/0.0007 + 0.0029 (M_h - 125.15); solved at α_s 0.118 and M_h 125.20 it gives M_t = 171.04, against the 170.81 of the three-loop instrument (iteration 140). The ±0.3 GeV of their table 2 is a non-perturbative uncertainty of order Λ_QCD in the pole mass (what iteration 140 called "theory 0.3").
- Steudtner 2024 (arXiv 2412.09241 table 1): M_t^σ = 172.4 ± 0.7 (threshold for absolute stability 171.10, -1.9σ), M_t^MC = 172.57 ± 0.29 (-5.1σ), LHC combination 172.52 ± 0.33 (-4.3σ); the 0.5 GeV between the Monte Carlo and the pole mass is Hoang's estimate cited there. Definition C of iteration 140 is now read at the source. These thresholds are for stability, not for λ(M_Pl) = 0; the two differ.
- Not read: the appendix of Holthausen et al. with the matching conditions; the formulas of Hamada et al. for the bare mass at two loops.

## Question

At the measured (M_t, M_h), how many of four independent Planck-scale conditions are met within the uncertainty, and how often would random (M_t, M_h) meet as many?

## Frozen list (from Holthausen, Lim and Lindner; nothing added after seeing a value)

At M_Pl, with the couplings of the three-loop instrument, in the convention of `rge134.py` (squared couplings G1 in SU(5) normalisation, Y = y_t², L = λ):
- C1: λ = 0.
- C2 (Veltman): 6λ + (9/4) G2 + (3/4)(3/5) G1 - 6 Y = 0.
- C3: β_λ = 0 with the one-loop beta function (as in their condition), the root of smaller |λ|.
- C5: γ_m = 0: 12λ + 6Y - (9/2) G2 - (9/10) G1 = 0.
C4 (λ = π) is excluded in their own paper and not used. The Hamada et al. condition (bare mass at two loops) is described, not gated: it is a refinement of C2 whose formula is not transcribed here.

## Statistic

For a draw, d_k = |λ(M_Pl) - λ_k| where λ_k is the value of λ the condition k asks for at M_Pl, given the other couplings of that draw. Condition k is met when d_k ≤ τ, τ = 0.0136 = 0.0029 per GeV (eq. 61 of Buttazzo et al.) times 4.7 GeV, the 3σ window on M_h of iteration 140 (σ 1.55 GeV incl. the assumed 1.5 GeV theory uncertainty). Statistic K = number of conditions met (0 to 4). Observed K_obs from the measured point (M_t 172.57, M_h 125.20, α_s 0.1180). Draws that blow up before M_Pl count as K = 0.

## Null (as iteration 134, both priors)

20,000 draws each of (M_t, M_h): P1 uniform [50, 300] GeV, P2 log-uniform [10, 1000] GeV; gauge couplings and α_s at their observed values; matching as in iteration 134 (y_t proportional to M_t, λ to M_h²); seed 2026141. The conditions are evaluated on each draw's own couplings, so their correlation (all depend on y_t) is in the null.

## Gates and reading fixed in advance

- **P-G0 (instrument)**: RC-G0 as in iteration 134; the condition values λ_k at the observed point are printed; at the iteration-134 doubly critical point (M_t 174.25, M_h 131.97) C1 and C3 are both met within 0.002.
- **P-G1, P-G2**: p = (1 + number of draws with K ≥ K_obs)/(N + 1) < 0.01 under P1 and under P2.
- Both met: lead 43 is strengthened ("the Planck point is special in more than one way", the number of bits being -log2 p). Neither met and both p > 0.05: the conditions count as one coincidence, recorded in `negatives.md`. Otherwise inconclusive, both numbers reported.
- Described, not gated: for each condition the top mass at which it is met at M_h 125.20; the number of conditions met by the same draws under the stricter τ/2.

## Limits known before

Not blind (the overlap of the bands near the measured point is what Holthausen et al. showed in 2012 and what motivated the list). The window τ is a choice tied to an assumed theory uncertainty. The conditions C2, C3, C5 are evaluated at tree level or one loop in the condition itself, as in their paper. One analyst.
