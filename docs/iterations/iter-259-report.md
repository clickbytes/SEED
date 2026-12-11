# Iteration 259 · computed intermediate FOUNDATION endpoint roots

Status: complete

The tracked THEORY-OF-OBJECTIVITY L11 solver and archived RG implementation reproduced all six printed controls within their stated precision. It then solved nine new conditions F1 and F2, including both geometric endpoint midpoints and the intermediate scalar threshold (10^6) GeV. The largest absolute (λ) or (β_λ) residual across the controls and intermediate roots was (1.05×10^{-15}). A second starting point reproduced the central intermediate root. The full run took about 44 seconds.

| Comparison with the predeclared log-bilinear interpolation | Genuine RG deviation |
|---|---:|
| At the midpoint of the lower two endpoint scales, scalar masses (10^3,10^6,10^9) GeV | (y_N) higher by 7.38–8.11%, translated heavy mass higher by 15.29–16.92% |
| At the midpoint of the upper two endpoint scales, same scalar masses | Heavy mass higher by 0.27–0.54% |
| At scalar threshold (10^6) GeV across all five endpoint scales | Portal κ higher by 4.42–4.53% |

For example, at (M_S=10^6) GeV and endpoint (8.626703×10^{18}) GeV the integration gives κ=0.0655436471 and (y_N=0.2610338587). The lower endpoint region has markedly more curvature than the upper region in this parameterization. The prior six-point secants remain descriptions of the finite grid. Intermediate inference by log interpolation can err by roughly 17% for the heavy mass even while reproducing every corner. These results use the same threshold assumptions and integrator as L11, so the small residuals are numerical checks, not an estimate of higher-order or physical uncertainty.

The script defaults to the local sibling THEORY-OF-OBJECTIVITY path and accepts an alternative checkout path as its first argument. It does not write to the sibling repository.

Reproduce with `python experiments/2026-12-11-iter259/intermediate.py`. [Full output](../../experiments/2026-12-11-iter259/output-rg.txt).
