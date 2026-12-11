# Iteration 270 · local scalar-threshold resolution at fixed L11 endpoints

Status: complete

At log threshold half-width (10^{-4}), all four combinations of endpoint and RK steps return zero change in the residuals and in the refitted roots. This is a grid plateau. The archived solver applies the threshold jump and activates terms at discrete RK evaluation locations, so an unchanged activation schedule yields an unchanged output.

Increasing the log threshold half-width to 0.05 gives the following finite refit responses.

| Endpoint midpoint | RK steps | log κ | log (y_N) | log heavy mass |
|---|---:|---:|---:|---:|
| Lower | 800 | +0.011446 | −0.000911 | −0.001822 |
| Lower | 1600 | +0.011628 | −0.001451 | −0.002903 |
| Upper | 800 | +0.012022 | −0.001211 | −0.002423 |
| Upper | 1600 | +0.014531 | −0.000356 | −0.000711 |

The implicit coupling secants computed from the residual Jacobian match the associated direct refits within (4.8×10^{-6}) in each component on the same grid. Yet the Yukawa response changes appreciably between grids. The portal response is substantially larger than the Yukawa response in every finite threshold perturbation, and the ordering of the Yukawa responses at lower and upper endpoints switches between resolutions. For comparison, the endpoint secants in [267](iter-267-report.md) gave Yukawa responses around 0.268 and 0.143. The fixed-grid threshold calculation supports directional contrast but supplies no extrapolated continuum derivative.

A sharper physics test needs threshold-aware matching that locates the jump continuously in the integration coordinate and checks successive numerical resolutions in a physical model. A subsequent comparison could test common high-scale assumptions using independent constraints on the scalar and neutrino sectors. These local couplings are model parameters, and the computed secants do not establish observable measurement precision or covariance.

Reproduce with `python experiments/2026-12-11-iter270/threshold_response.py`. [Full output](../../experiments/2026-12-11-iter270/output-threshold.txt).
