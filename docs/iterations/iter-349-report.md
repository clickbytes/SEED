# Iteration 349 report · archived multistart contrast minimization

Status: complete

Probe 388 used the second successful 317 crossing at phase 255°, both fixed splittings \((0.002514, 0.0000745)\,\mathrm{eV}^2\), and reactor \(\sin^2\theta_{13}=0.021552683866168\). This is near but not identical to the separate 313 reactor coordinate 0.02157. All eight starting pairs and all eight optimizer endpoints passed direct reconstruction of the quark contrasts, heavy ratio, common neutrino angles, phase and mass, and original gate. No endpoint met the exact equality threshold of 10⁻⁸.

| Pairs | Starting maximum contrast range | Terminal maximum contrast range |
|---|---:|---:|
| First four | 2.986799–2.992714 | 0.124630–0.124766 |
| Last four | 2.659262–2.665190 | 0.0904564–0.0905926 |

The best maximum was **0.090456412943**. Its five raw differences (102 minus 120), ordered as in 344, were +0.000904564, +0.000904564, −0.000230664, +0.000572097, and −0.490341°. Its 102 heavy ratio was 1.9999999800, its 120 original gate was 0.9999999800, and reconstructed gate/chart feasibility slack was about 10⁻⁸. All eight solver statuses were non-success despite verified and improved endpoints. The two ranges illustrate sensitivity to starting geometry, not proven basin optima. Inputs differ from 344, so the smaller attained maximum does not imply a better optimum at either 344 phase. This is diagnostic and supplies no independent empirical evidence or global result.

Reproduce with `python experiments/2026-12-11-iter349/multistart.py`. [Full output](../../experiments/2026-12-11-iter349/output-multistart.txt).
