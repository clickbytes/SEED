# Iteration 188 · an exact quark phase decoder fits existing direct diagnostics

The [registered decoder](iter-188.md) reconstructs the three direct input moduli with no fit to the CP angle or the bottom-meson mixing ratio. Its zero-direct-1–3 assumption and single imaginary phase are motivated by the published quark phase sum rule. Matrix unitarity, modulus reconstruction, and all three triangle angles passed on 100,000 Gaussian draws. [Quark phase sum rule](https://arxiv.org/abs/0910.5127).

| Quantity | Exclusive input centre | Propagated 2.5%–97.5% | Centre replacing only Vub with inclusive value |
|---|---:|---:|---:|
| Modulus ratio Vtd/Vts | 0.20910 | 0.20349–0.21403 | 0.20525 |
| γ | 66.39° | 63.53°–69.14° | 64.26° |
| α | 88.846° | 88.750°–88.950° | 88.774° |

The two registered diagnostic measurements give |Vtd/Vts|=0.207±0.001±0.003 and γ=68°±4°. Both agree within the scale of their quoted errors. The model's propagated correlation between the two quantities is 0.952. The linear conditional model width of γ at a fixed exact ratio is 0.441°, down from 1.435° marginally. Combining the actual measurements would still need their errors and a joint likelihood. Counting the marginal scores as independent model predictions would misrepresent their shared inputs. [PDG CKM review](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-ckm-matrix.pdf).

The narrow angle α is a consequence of this exact benchmark with only input errors. It could motivate a separate direct measurement test after allowing physically justified deviations from exact texture zeros and the relative phase. The old measurements are retrospective. No newly sealed result or evidence bits are assigned in this iteration.

Run `python experiments/2026-12-10-iter188/quark_phase.py`. [Full output](../../experiments/2026-12-10-iter188/output-quark.txt).
