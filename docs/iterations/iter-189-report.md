# Iteration 189 · the sharp quark α benchmark depends on texture assumptions

The [registered stress test](iter-189.md) refit all three direct CKM moduli after each relative phase or complex 1–3 rotation. The exact starting value was 88.84609°, reproducing 188. Each row used 4,987 points including the input corners, and all modulus, triangle and unitarity errors were below 3×10⁻¹⁴ in their respective units.

| Relative phase width | Direct rotation radius | Range of α reached |
|---:|---:|---:|
| 1° | 0 | 87.627°–90.064° |
| 0° | 10⁻⁵ | 88.492°–89.248° |
| 3° | 10⁻⁴ | 84.032°–94.024° |

The direct isospin determination is 84.1° with +3.7°/−3.0° uncertainties. Its centre can be reproduced without the added rotation if the relative phase at the central input moduli is 85.295°. Thus the broad combined stress includes the direct centre, while the two smaller sensitivities leave a residual difference in the central values. This uses the sampled ranges as witnesses, not as confidence regions or rigorous outer limits. [PDG direct α, eq. 12.23](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-ckm-matrix.pdf).

The very narrow input-only result from 188 is insufficient for a robust forecast if relevant phase or texture corrections are unconstrained. This result leaves the underlying model and its corrections open. A specific symmetry and matching model could determine whether the narrow prediction is physically appropriate. The stress scenarios are not such a matching model. No evidence bits or sealed row were assigned.

Run `python experiments/2026-12-10-iter189/quark_stress.py`. [Full output](../../experiments/2026-12-10-iter189/output-stress.txt).
