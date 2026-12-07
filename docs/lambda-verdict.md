# Are λ and the seed possible? Verdict of branch Λ (2026-12-07)

![What the repository found about lambda as the main parameter: five hypotheses with their verdicts](figures/lambda-verdict.svg)

Synthesis of [`plan-lambda.md`](plan-lambda.md) after iterations [140](iterations/iter-140-report.md) and [141](iterations/iter-141-report.md). Figure: [`../scripts/make_lambda_verdict_figure.py`](../scripts/make_lambda_verdict_figure.py). λ here is the Higgs quartic λ_H; the seed of [`seed-function.md`](seed-function.md) is a different object.

## 1. Answers

| question | answer | where |
|---|---|---|
| Does λ generate the other couplings (the redrawn figure's chain "SEED(λ) → … → mass")? | **No, in the Standard Model.** Setting λ(M_t) to 0 changes g1, g2, g3 at the Planck scale by 1e-4 % and y_t by 0.13 %; +1 % in y_t changes λ(M_Pl) by -100 %. Every published reduction of couplings puts α_s in front and misses 125 GeV (61 to 155 GeV). | iteration 140 (Λ1), Λ5 by citation |
| Is λ an output, fixed by λ(M_Pl) = 0? | **Possible, marginal.** Needs a top pole mass of 170.81 GeV; the measured values are 2.32, 2.21 and 1.86 σ away with the full budget. The verdict rests on one top-mass definition and two stated choices. | iteration 140 (Λ2) |
| Is the stronger condition λ = β_λ = 0 true? | **No.** Doubly critical point M_h = 131.97 GeV against 125.20: 4.4 σ. | iteration 140 (Λ3) |
| Do several independent Planck-scale conditions agree at the measured point? | **No.** Of four conditions from the 2012 list only λ = 0 is met (Veltman needs M_t 169.25 GeV); p = 0.040 and 0.033, gate 0.01 not met. | iteration 141 (Λ4) |
| Is the seed of the programme λ_H? | **Nothing supports it.** At most λ_H(M_Pl) = 0 is one boundary condition: one input of 28, 10 to 12 of the 263 bits. | this page |

## 2. What the surviving hypothesis predicts and what kills it

H-Λ1: if λ(M_Pl) = 0 (given the gauge couplings and α_s), the top pole mass is 170.81 GeV (170.97 ± 0.48 with the full matching of iteration 146) (0.38 GeV of that comes from the α_s uncertainty). It is killed by a pole-mass measurement beyond 5 σ of the budget, or by the cross-section value of Steudtner (172.4 ± 0.7) moving up. It is a lead (43), not a finding: not blind, one analyst, tree-level matching away from the reference point.

## 3. All ten seed families against what the repository holds

Iteration 142 ran a registered test for SEED-01 and SEED-02; for the others no new run: the stopping rule of [`report.md`](report.md) (section 6) and the closed branches X.1 and X.2 of [`plan-tree.md`](plan-tree.md) close further numerical searches on the inputs, and a family without a fixed form and a control written before the run cannot be tested without becoming numerology (hard rule 2). What can be said is where each family stands, from records already in the repository.

| family | status | basis |
|---|---|---|
| SEED-01 powers of λ | **not supported** (iteration 142: one seed with integer charges fits random masses as well as the nine real ones, p = 0.434) | F003; closed branches X.1, X.2 |
| SEED-02 exponentials A_i exp(-B_i/λ) | real for one scale (Λ_QCD); in the form with integer B_i, the same test as SEED-01 (iteration 142, p = 0.434) | `seed-function.md` section 7; X.2 reopens only with quark masses known to 4.6e-4 |
| SEED-03 one common energy scale | the Standard Model gauge couplings approach but do not meet (described in iteration 143: spread 7.7 % at best, crossings from 1e13 to 3e16 GeV); the registered test missed its own control gate (iteration 145 re-read it with a corrected, post hoc gate: they do not meet, ratio 6.9) (0.0112 against 0.01), so no verdict **Closed by citation in review 154**: the couplings of the Standard Model have been known not to meet since 1991 (Amaldi, de Boer and Fürstenau; Langacker and Luo; Ellis, Kelley and Nanopoulos), so this verdict does not rest on the post hoc gate. | `seed-function.md` section 4; iteration 143 |
| SEED-04 RG invariants, reduction of couplings | **closed for the Standard Model**: every published reduction misses 125 GeV and uses α_s as primary | Λ5, this branch |
| SEED-05 common critical point | **the one family with a standing, marginal result**: λ(M_Pl) = 0 at 1.9 to 2.3 σ; the strong form excluded at 4.4 σ; no second condition met | iterations 140, 141; lead 43 |
| SEED-06 eigenvalues of one operator | held: the plan (iteration 131, lead 42) was stopped by the owner and has not been run | lead 42 |
| SEED-07 geometry and topology | narrowed: the Z6 quotient does not select the observed skeleton beyond six multiplets or with SU(2) triplets Review 154: the modulus τ of modular flavour symmetry is the shape of a torus, so the published geometric seed belongs to this family (rows E6 to E8 in `predictions.md`). | iteration 136, lead 40 |
| SEED-08 a discrete generating rule | not forced: anomaly cancellation and Witten leave every odd N_c, generations not fixed | iteration 115, lead 27 |
| SEED-09 one scalar field | the Higgs is that field and λ_H is its coupling; the running shows it does not drive the other couplings Review 154: the Higgs may also be the inflaton (row E10), which turns A_s into ξ and predicts n_s and r. The verdict above covered only the couplings. | H-Λ0, iteration 140 |
| SEED-10 combinations | no form fixed, so nothing to test Review 154 proposes a form for the owner: SEED-05 + SEED-09 + SEED-07 (criticality at the Planck scale, the Higgs as the inflaton, one modulus near a symmetric point). Its predictions are rows E1, E8 and E10. Iteration 155: scored by the bit rule, it does not pay for its choices (best −8.15 bits); only the sealed rows can change that. | n/a |

**Verdict on the seed.** A seed in the sense of `seed-function.md`, one parameter plus a short decoder that predicts constants it was not fitted to, has not been found, and no family passes the out-of-sample test of section 1 of that page. The one structure that survives is a single boundary condition on λ_H, which removes one input of 28 and is marginal against the measured top mass. Two routes remain open and neither is a computation on the known inputs: the spectral family of lead 42 (owner's decision) and a new measurement of the top pole mass.

## 4. What remains

- Λ0.1: the appendix of Holthausen et al. was read (the formulas of C2, C3, C5 of iteration 141 match theirs, eqs. A3, A11, 3); the two-loop bare-mass condition of Hamada et al. was run in iteration 144 (critical M_t 169.19 GeV, T = 4.45, disfavoured).
- Hamada et al.'s condition (bare Higgs mass zero at M_Pl): done in iteration 144, see the report.
- Numbers 140 to 143 and probes 180 to 183 are provisional against the other session.
