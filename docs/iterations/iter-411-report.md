# Iteration 411 · independent derivative prediction at the three turning references

Status: complete

Let (s=log M_S), (f(s)=log μ_{m end}) and (g(s)=log κ) on the continued endpoint branch. At a stationary point (s_0), the quadratic approximation gives (f(s)-f(s_0)=a(s-s_0)^2/2) with (a=f''(s_0)>0). The two roots at log depth (d) are separated by (2sqrt{2d/a}) to leading order. With (b=g'(s_0)), their log portal separation is (2bsqrt{2d/a}) to the same order. No previously measured separation enters (a) or (b).

| Light mass (eV) | (a), cutoff curvature | (b), portal slope | Predicted normalized scalar/portal separations |
|---:|---:|---:|---:|
| 0.051218963 | 0.001045269 | 0.028816692 | 87.484477 / 2.521013 |
| 0.048573573 | 0.001021332 | 0.028719334 | 88.503699 / 2.541767 |
| 0.053421680 | 0.001066641 | 0.028902855 | 86.603601 / 2.503091 |

These are the 800-step, 0.01 log half-width estimates from independent symmetric RG fits. All 30 roots pass the natural heavy threshold and endpoint checks, with largest absolute residual (8.36×10^{-16}). Across both step resolutions and both derivative widths, the predicted ratios agree with the prior 1/4-depth matched-root ratios to within **0.0078%**. The residual sign is negative for every tested coefficient. This checks the leading square-root coefficient quantitatively. It is not a bound on the Taylor remainder or proof of a smooth fold under model changes.

Reproduce with `python experiments/2026-12-11-iter411/derivative_coefficients.py`. [Full output](../../experiments/2026-12-11-iter411/output-coefficients.txt).
