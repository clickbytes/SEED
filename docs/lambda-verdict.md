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

H-Λ1: if λ(M_Pl) = 0 (given the gauge couplings and α_s), the top pole mass is 170.81 GeV (0.38 GeV of that comes from the α_s uncertainty). It is killed by a pole-mass measurement beyond 5 σ of the budget, or by the cross-section value of Steudtner (172.4 ± 0.7) moving up. It is a lead (43), not a finding: not blind, one analyst, tree-level matching away from the reference point.

## 3. The other seed families of `seed-function.md`

The branch tests only the family SEED-05 (a common critical point) and, through H-Λ4, SEED-04 (reduction as an RG invariant). The rest are not tested here and nothing in this branch changes what the repository already says about them (section 7 of `seed-function.md`): SEED-01 (powers of λ) is constrained by F003 (no short formula within 3σ); SEED-02 (exponentials) is real physics for one scale and explains nothing if fitted one constant at a time; SEED-06 (eigenvalues of one operator) is lead 42, held; SEED-03, 07, 08, 09 and 10 have no registered test. Whether any of them can be turned into a test with a control written before the run is the open question of the seed, not of λ.

## 4. What remains

- Λ0.1 not finished: the appendix of Holthausen et al. (matching conditions) and the two-loop bare-mass formulas of Hamada et al. are unread.
- Hamada et al.'s condition (bare Higgs mass zero at M_Pl for M_t = 169.8 GeV) is not transcribed; it would refine C2 of iteration 141.
- Numbers 140 and 141 and probes 180 and 181 are provisional against the other session.
