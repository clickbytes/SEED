# Iteration 267 · local conditioning of the intermediate L11 roots

Status: complete

At 1600 RK steps the two midpoint roots give the following local diagnostics for perturbations in natural-log coordinates. Equation units are (10^{-3}) for λ and (10^{-5}) for (β_λ) in the scaled condition column.

| Endpoint midpoint | Scaled condition number | Row-normalized condition number | Refit secant for log κ | Refit secant for log (y_N) | Implied log heavy-mass response |
|---|---:|---:|---:|---:|---:|
| (4.578525×10^{18}) GeV | 1.7778 | 1.6687 | 0.021534 | 0.267818 | 0.535636 |
| (1.025894×10^{19}) GeV | 1.2965 | 1.2036 | 0.020219 | 0.142916 | 0.285833 |

The implicit responses and centered secants of the re-solved roots agree to (8.2×10^{-9}) or better for every component in the recorded checks. Doubling the RK steps shifts the refit Yukawa slopes by at most (8.27×10^{-5}). In these coordinate conventions the stronger heavy-mass response at the lower midpoint coexists with modest local conditioning rather than a nearly singular two-equation solve. The heavy-mass response is twice the Yukawa response at fixed light mass. These local step checks leave broader derivative behavior, other RG prescriptions and measurement uncertainty open.

Reproduce with `python experiments/2026-12-11-iter267/conditioning.py`. [Full output](../../experiments/2026-12-11-iter267/output-conditioning.txt).
