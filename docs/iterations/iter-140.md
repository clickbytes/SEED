# Iteration 140 plan (2026-12-07): branch Λ, steps Λ1 to Λ3 (who sets whom; the full error budget of λ(M_Pl) = 0; the strong form)

Branch plan: [`../plan-lambda.md`](../plan-lambda.md). Committed before the recorded run. The number 140 and probe 180 are provisional: the other session plans 139 with the same probe 180, 137 and 131; the audit wants contiguous ids, so the numbers are renumbered at merge if needed. Λ0.1 (full reading of Holthausen et al., Hamada et al., Steudtner, Froggatt and Nielsen) is not done in this iteration: the inputs below are at the read level stated, and every result that leans on a "search summary" number says so.

## Instrument

`experiments/2026-12-07-iter140/lambda140.py` imports `rge134.py` unchanged (three-loop, validated in iteration 134 by RC-G0, re-run here) and the matching of `crit134.py`: y_t(173.34) scales with M_t, λ(173.34) with M_h², α_s through the linear coefficients of Buttazzo et al. eq. 59.

**L-G0 (instrument).** (a) RC-G0 re-run: five couplings at M_Pl within 0.001 of the paper. (b) The M_t that makes λ(M_Pl) = 0 at the observed M_h = 125.20 and α_s = 0.1180 lies within 0.5 GeV of 171.0 GeV, the value iteration 134 took from the linear formula of Buttazzo et al. (the coefficients are not re-read here).

## Λ1: who sets whom

Response matrix R_ij = relative change of coupling i at M_Pl per +1% of coupling j at M_t, for g1, g2, g3, y_t, λ, at 1, 2 and 3 loops (finite difference +-1%). Removal test: λ(M_t) set to 0.
- **L1-G1**: with λ(M_t) = 0, g1, g2, g3 at M_Pl change by less than 1% each (3 loops).
- **L1-C (controls)**: the column "y_t acts on λ" has |R| above 1 (else the instrument is blind); a planted toy (a term 5 K λ G3² added to the g3 beta function) must give a g3 response above 1% in the same test.
- Reading: G1 met → H-Λ0 not supported, to `negatives.md`. Not met → instrument suspected first. Not blind (seen before the plan).

## Λ2: the full budget

For each top-mass definition: M_meas ± σ_exp, plus a scheme uncertainty σ_sch, plus a matching theory uncertainty σ_th = 0.3 GeV (assumption, taken from the 0.3 GeV non-perturbative figure of Buttazzo et al. as cited in iteration 134; stated as a choice), plus the propagation of α_s (±0.0009) and M_h (±0.11 GeV) through the derivative of the critical M_t, computed by the instrument. Total in quadrature.

| id | definition | M_meas ± σ_exp | σ_sch | read level |
|---|---|---|---|---|
| A | PDG direct (Monte Carlo) average | 172.57 ± 0.29 | 0.5 | PDG (data/pdg-2024/values.md); scheme from iteration 134 report |
| B | ATLAS + CMS combination (Monte Carlo) | 172.52 ± 0.33 | 0.5 | search summary of Steudtner arXiv 2412.09241 |
| C | PDG cross-section value (pole) | 172.4 ± 0.7 | 0 | search summary of Steudtner arXiv 2412.09241 |

T = |M_meas - M_crit| / total σ.
- **L2-G1 (reading, fixed now)**: T < 2 for at least one definition → H-Λ1 alive, critical pole mass with its uncertainty goes to the watch list. 2 ≤ T ≤ 5 for all → strained. T > 5 for all → rejected at M_Pl.
- Described, not gated: T at the reduced Planck mass 2.44e18 GeV; the scale where λ crosses zero at M_crit.
- Limit known before: definition C and B depend on a search summary; reading them in Λ0.1 can change T by their quoted numbers, not by the method.

## Λ3: the strong form

Doubly critical point (λ = β = 0 at M_Pl) found on the grid M_h 110 to 150 in steps of 0.25 GeV for the observed α_s, and at α_s ± 0.0009. Miss in M_h: ΔM_h = M_h(double) - 125.20, in units of σ = sqrt(0.11² + (dM_h/dα_s · 0.0009)² + 1.5²), where 1.5 GeV is the theory uncertainty of the Higgs-mass bound of Buttazzo et al. (a choice, stated). **L3-G1**: ΔM_h / σ above 3 → H-Λ2 recorded as excluded, with Froggatt and Nielsen's 135 ± 9 GeV beside it.

## Limits

One analyst, one implementation; tree-level matching away from the reference point (as in 134); y_b, y_τ dropped; two of three top-mass inputs and the theory numbers are not read at the source yet.
