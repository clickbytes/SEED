# Iteration 205 — conditional Majorana-mass sensitivity

## Scope and locked procedure

This is a fixed-witness sensitivity audit, not a new scored search. It uses the two alignment-120 vectorlike operator realizations and the alignment-102 realization stored in iter200/201; it also re-evaluates the best three zero-mismatch, second-CP-half witnesses per component from iter206. For the iter200/201 local stress, all seven inverse-fit coordinates are held fixed and the charged-lepton relative phase is offset by −2°, −1°, 0°, +1°, +2°. A row is retained only when the existing inverse gate is ≤1. No point is refit or selected by the new phase scan. Iter206 checks use its stored η=0 points without perturbation.

The mass calculation reuses the established direct matrix element in `lepton_holdout.py`; its internal two-term mass-bound assertion is kept. Iter206's stored δ and mass are regenerated with this evaluator from its stored physical inputs to numerical tolerance 10⁻⁸. Full values, gates and per-witness profiles are in `results.json`. Iteration 204 independently verifies selected masses through Takagi reconstruction.

## Findings

For the shared `(6, 2/3, 9/2)` operator, the iter206 η=0 best-three witnesses give:

| CSD2 alignment | mββ range over selected numerical witnesses |
|---|---:|
| 102 | 3.149–3.170 meV |
| 120 | 2.473–2.496 meV |

Their midpoint separation is 0.675 meV, or 23.9% of the pooled midpoint (2.812 meV). If one imagines two independent measurements with equal Gaussian fractional error, this corresponds to at most 16.9% error per measurement for 1σ midpoint separation, or 5.64% for 3σ. These are conditional discrimination targets, not experimental mass-estimation uncertainties. The three seeds are correlated optimizer runs, not independent samples; their spread is not a statistical confidence interval.

The earlier iter200/201 fixed-witness phase stress gives wider branch-dependent ranges. On the reflected branch, viable scan points cover 3.077–3.162 meV (102) and 2.454–2.824 meV (120); the midpoint separation is 0.481 meV (16.7% of the pooled midpoint). On the other branch, the corresponding ranges are 3.060–3.088 and 2.518–2.523 meV. Some points fail the existing gate under phase offsets and are excluded. This illustrates local matching sensitivity; it is not a full profile or a global range.

For scale, the complete KamLAND-Zen result reports 28–122 meV depending on nuclear matrix elements. LEGEND-1000 projects 9–19 meV at 90% C.L. (10–20 meV at 3σ discovery). Thus these witnesses do not imply a near-term direct 0νββ test of their predicted mass. Any future claim distinguishing alignments 102 and 120 through mββ needs a common likelihood with oscillation inputs, ordering, lightest mass and Majorana-phase assumptions, plus nuclear-matrix-element uncertainty; treating the numerical starts or the two CP branches as independent observations would overstate the evidence. A decay-rate interpretation also assumes light-Majorana-neutrino exchange dominates.

Sources checked 2026-12-11:

- KamLAND-Zen Collaboration, [complete KamLAND-Zen dataset](https://arxiv.org/abs/2406.11438), including the mechanism-dependent 90% C.L. mass limit.
- LEGEND Collaboration, [LEGEND-1000 sensitivity](https://legend-exp.org/science/legend-pathway/legend-1000), including the projected mass reach and its light-neutrino-exchange assumption.
