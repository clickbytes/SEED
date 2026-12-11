# Iteration 226 — FOUNDATION dependency and forecast-independence audit

Status: preregistered before the control run. This is a read-only audit of existing records; it creates no new forecast and books no evidence bits.

## Question

Do the repository's recorded F1/F2 endpoint and tangency values reproduce from their stated numbers, what correlations prevent double-counting, and what exact exposure qualifies as independent evidence for E16/E17/E18?

## Frozen scope and inputs

Use only values already recorded in `docs/foundation.md`, `docs/predictions.md`, `docs/sealed-rows-map.md`, and the cited iteration reports. No external values or post hoc replacements are introduced.

- F1 endpoint is λ_H(M_Pl)=0 at M_Pl=1.22×10¹⁹ GeV. The sealed E1/E14 values are 170.97±0.48 GeV pole and m_t(m_t)=161.44±0.29 GeV.
- The exploratory tangency value is 170.776 GeV; the text says the full three-endpoint-scale F1 critical-mass spread is about 0.03 GeV. The older paired run reports 170.81 GeV at M_Pl and 170.79 GeV at its reduced endpoint. Keep these records separate; do not combine precision from unlike runs.
- F2-end is β_λ(M_Pl)=0. The recorded standard-model residual at F1 is +1.3×10⁻⁴; the recorded singlet case is +7.0×10⁻⁵. The foundation page reports an approximately 1.9 factor under endpoint changes but does not print the raw β values at each endpoint. The control will flag this as not numerically reproducible from the local raw record, rather than infer the scale ratio from unrelated model points.
- Tangency is min_μ λ_H(μ)=0, with its touching scale recorded as about 4.8×10¹⁷ GeV. It is not F2 at M_Pl.
- Reproduce E1 and E14 quadrature budgets and E1's recorded T values from the listed components. Record the missing alpha_s prediction/measurement covariance explicitly; do not invent one.
- Verify the E16 central relation and three-marginal-error rectangle from its sealed input values; verify E17's central-angle equation for T=1/6. Do not treat marginal phase windows as joint confidence regions.

## Dependency and independence audit

Explicitly test/document these dependency groups:

1. E1, E2 and E14 are readings of the same F1 condition; E1/E14 also reuse the same latent top mass in different schemes. E5's current status depends on E1. Count this as one top/F1 test, not four.
2. E16/E17 can share DUNE/Hyper-K beam exposure and PMNS observables. They are not independent if they use the same release; require a joint likelihood or a documented disjoint exposure. Respect E16's no-external-reactor rule and E17's joint-region rule separately.
3. E18's current PDG direct combination and Belle II comparison contain overlapping existing data. Neither is prospective confirmation. Only post-registration new direct-isospin exposure can qualify.
4. F1/F2 endpoint, tangency, and V2 are distinct theoretical branches sharing inputs and RGE machinery. A changed endpoint or branch is a sensitivity/pivot analysis, not a second independent observation.

## Controls and decision

The executable control will recompute arithmetic, verify source phrases, and emit the qualification/pivot rules below. A control failure stops interpretation. Missing raw endpoint β values is recorded as an evidence gap, not repaired with a guessed calculation.

- **F1:** reproduce its stated error and current T values. A future result updates the sealed E1/E14 outcome once; agreement supports only F1-end under the stated spectrum, scheme and thresholds.
- **F2:** report the recorded residuals and their model assumptions. A top-mass measurement does not directly measure β_λ. If end-scale values remain unrecorded, preserve that limitation. Changing to tangency or V2 requires its own frozen definition and forecast.
- **E16/E17/E18:** if eligibility fails, the joint likelihood is absent, or exposure is not demonstrably new/disjoint, mark `PENDING`; book zero bits. If eligible, apply only the registered decision thresholds, keeping E16, E17 and E18 in their own evidence families.

## Stop rule

Stop after one deterministic control run. Do not re-estimate a sealed prediction, seek alternate scales to improve agreement, or infer evidence from internal fits. The later N-sector review may supply exposure metadata, but does not alter this F audit's frozen arithmetic or qualification criteria.
