# Iteration 155 plan (2026-12-07): the bit budget of the candidate SEED-10 form, by the rule of the seed framework

Owner, 2026-12-07, on the candidate form of SEED-10 (review 154, section 3): "does the new lead look better, or do we only have to describe it?"; then "first one, yes" (the bit budget). Committed before any number is computed. Probe 194. Gated by the framework's condition 1 ([`seed-framework.md`](../seed-framework.md) section 1).

## The candidate

SEED-05 + SEED-09 + SEED-07: λ = 0 at the Planck scale (row E1), the Higgs as the inflaton (rows E9, E10, scored as one prediction because both give n_s = 1 − 2/N at leading order), one modulus τ for the leptons (rows E6, E7; Criado and Feruglio 2018). Rows E8 (δ in normal ordering, not measured beyond its prior: NuFIT 6.0 finds normal ordering consistent with CP conservation within 1σ), E11 (selection: the rule and the null share the prior, so bits are not defined) and every bound (r, Σm) score 0 bits.

## Rule (fixed now)

For each predicted observable, the information is the log-likelihood ratio against a uniform null over a range R fixed below:
bits = log2( R · φ(x; μ, σ) ), with φ the normal density, μ ± σ_pred the prediction, x ± σ_meas the measurement, σ² = σ_pred² + σ_meas². A miss costs bits; a hit inside a narrow prediction earns them.
Only observables beyond the parameters fitted are counted (an input consumed to fix a parameter earns nothing).

net = Σ bits − log2(N_family) for each part − log2(C(9, 3)) = 6.39 bits for choosing three families after seeing which live.

| part | observable | prediction | measured | R | N_family |
|---|---|---|---|---|---|
| λ = 0 at M_Pl | top mass | 170.97 ± 0.48 GeV (iteration 146) | A 172.57 ± 0.58; B 172.52 ± 0.60; C 172.4 ± 0.7 (iteration 146, scheme included) | 150 GeV ([100, 250]) | 8 Planck-scale conditions tried here (iterations 134, 140, 141, 144) |
| Higgs / R² inflation | n_s | N uniform in [50, 60]: mean 0.9635, σ_pred 0.0019 | Planck 2018 0.9649 ± 0.0042; Planck + ACT DR6 + DESI 2025 0.9743 ± 0.0034 | 0.2 ([0.9, 1.1]) | 193 single-field models (Martin, Ringeval, Trotta and Vennin 2014) and 74 (first ASPIC set) |
| τ, model 1 (inverted) | sin²θ23, δ/π (the predictions of their appendix C) | 0.578 ± 0.004, 1.529 ± 0.003 | their table 3, inverted: 0.56 ± 0.03, 1.52 ± 0.14 | 1, 2 | 100 and 1000 modular models (count not read; the 2023 review of Ding and King covers several groups, double covers, GUTs and top-down constructions) |
| τ, model 2 (normal) | same | 0.457 ± 0.005, 1.437 ± 0.008 | normal: 0.55 ± 0.03, 1.32 ± 0.19 | 1, 2 | same |

Reported at both ends of every range: best case (the best measurement definition, the smaller family count, the better τ model) and worst case.

## Reading (fixed now)

net > 10 bits in the best case → condition 1 of the framework is met; 0 to 10 → positive, below the bar; below 0 → the candidate does not pay for its choices. Described, not gated: the bits each sealed row would earn if the coming measurement lands on its centre with the expected precision (top mass ± 0.1 GeV at a threshold scan; ln r ± 0.3; δ ± 15°), charged only log2 of the number of sealed rows.

## Limits known before

The ranges R and the family counts are choices (stated, both ends reported); the τ data are the 2018 inputs printed by the paper, not NuFIT 6.0; one analyst.
