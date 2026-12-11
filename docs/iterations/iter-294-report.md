# Iteration 294 · event-aware endpoint roots and tangency families

Status: complete

At scalar mass (10^6) GeV and input neutrino mass 0.05 eV, simultaneous endpoint F1/F2 selects (y_N=0.174402) at the reduced Planck endpoint and (0.274132) at the full Planck endpoint. Their seesaw masses are (1.84395×10^{13}) and (4.55580×10^{13}) GeV respectively. The full-scale endpoint root is classified just inside the boundary by the 400-step Hermite stencil and at the boundary at 800 steps. Both scales agree with the endpoint to better than (10^{-13}) relatively.

The separate tangency condition permits all three tested Yukawa inputs after adjusting κ. The table shows the minimizing scale and location for the 800-step roots.

| (y_N) | Reduced Planck | Full Planck | Seesaw mass in either tangency fit |
|---:|---|---|---:|
| 0.10 | (1.747071×10^{18}) GeV, interior | (1.747071×10^{18}) GeV, interior | (6.06243×10^{12}) GeV |
| 0.20 | (2.43×10^{18}) GeV, boundary | (3.074753×10^{18}) GeV, interior | (2.42497×10^{13}) GeV |
| 0.27 | (2.43×10^{18}) GeV, boundary | (1.087207×10^{19}) GeV, interior | (4.41951×10^{13}) GeV |

The classifications of all six tangency cases survive step doubling. The largest relative changes in κ and minimizing scale are (2.07×10^{-9}) and (3.98×10^{-8}) respectively. The largest tangency residual is (2.05×10^{-15}). Interior tangency slopes are zero by construction in the Hermite interpolation. The last two reduced-endpoint tangency fits have slopes about (−1.05×10^{-5}) and (−6.41×10^{-5}), so they do not satisfy the separate F2 endpoint condition.

At the full endpoint, even requiring an interior minimum leaves at least three distinct massive solutions in this finite sample. The endpoint prescription selects one Yukawa on each tested boundary, while the separate minimum prescription admits multiple Yukawas, with different masses supplied by the same seesaw conversion. These are conditional solver results at selected inputs. They do not prove global uniqueness of the simultaneous root or a continuum of tangency solutions.

Reproduce with `python experiments/2026-12-11-iter294/tangency.py`. [Full output](../../experiments/2026-12-11-iter294/output-tangency.txt).
