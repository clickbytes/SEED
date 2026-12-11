# Iteration 373 · cutoff turning persists for two alternate light masses

Status: complete

Both edge light masses produce a bracket of opposite cutoff slope signs inside the original (10^3)–(10^4) GeV decade. All recorded main solves meet the endpoint residual gate, with largest absolute residual (5.28×10^{-16}). Direct 1600-step refit slopes verify both bracket sides.

| Fixed light mass (eV) | Scalar bracket (GeV) | Direct log cutoff slopes | Direct log portal slopes |
|---:|---:|---:|---:|
| 0.04857357 | 1910.953–1980.957 | −9.134×10⁻⁶, +2.755×10⁻⁵ | +0.0287561, +0.0286083 |
| 0.05342168 | 1843.423–1910.953 | −2.508×10⁻⁶, +3.576×10⁻⁵ | +0.0289126, +0.0287639 |

The central 368 bracket was 1843.423–1910.953 GeV. The lower-light branch shifts to the adjacent higher scalar interval. At their shared node of 1910.953 GeV, the two light inputs give distinct cutoff slope signs, and the portal slopes remain positive on all verified sides. This demonstrates that the local cutoff turning pattern survives these light-mass changes, with a shifted bracket in the sampled lower-light case. It does not certify a single turning point or monotonic variation of its location for additional light masses.

Reproduce with `python experiments/2026-12-11-iter373/light_brackets.py`. [Full output](../../experiments/2026-12-11-iter373/output-light-brackets.txt).
