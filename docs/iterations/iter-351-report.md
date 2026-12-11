# Iteration 351 · scalar profile at two alternate mass combinations

Status: complete

Two portal-edge inputs from 316 have identical heavy mass and light masses 0.04857357 and 0.05342168 eV. The lower-light profile passed all ten initial roots. The higher-light profile passed seven of ten initially. Its three fine-grid high-threshold starts at (10^7), (10^8) and (10^9) GeV missed the residual gate. A recorded bounded retry used starts interpolated between the verified (10^6) GeV center and the independently verified coarse (10^9) GeV edge, with a centered numerical Jacobian. All three retries passed. Both profiles therefore contain verified roots at every predeclared threshold; the original misses remain in the output.

| Light mass (eV) | Verified finite log portal slopes | Verified finite log cutoff slopes |
|---:|---:|---:|
| 0.04857357 | 0.00509726–0.02691520 | 0.00044540–0.00505354 |
| 0.05342168 | 0.00511125–0.02692345 | 0.00050655–0.00526774 |

Both portal and cutoff rise strictly between the sampled scalar nodes. Both target portal values agree with the (10^6) GeV roots to better than (1.9×10^{-9}) relatively at the tested resolutions. Machine-level signs of that central target difference shift the raw bracketing cell on step doubling. The central target match, rather than a subgrid crossing difference, is the supported conclusion. Across shared nodes, step doubling changes either fitted quantity by at most (2.12×10^{-9}) relatively. The calculation does not prove that the profile is continuously monotone or that it contains every possible root.

Reproduce with `python experiments/2026-12-11-iter351/edge_profiles.py`. [Full output](../../experiments/2026-12-11-iter351/output-edge-profiles.txt).

Replay the bounded recovery with `python experiments/2026-12-11-iter351/retry_edges.py`. [Recovery output](../../experiments/2026-12-11-iter351/output-retry.txt).
