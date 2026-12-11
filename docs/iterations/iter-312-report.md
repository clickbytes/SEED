# Iteration 312 · inferred cutoff sensitivity at a common heavy mass

Status: complete

At cutoff (8.835052×10^{18}) GeV and common heavy mass (4.073467×10^{13}) GeV, the endpoint roots give this response matrix in logarithmic coordinates.

| Output | With respect to cutoff at fixed heavy mass | With respect to heavy mass at fixed cutoff |
|---|---:|---:|
| Portal coupling | +0.01939773 | −0.00241997 |
| Light mass | +0.30656710 | −0.98917351 |

The determinant of the local response from (cutoff, heavy mass) to (portal, heavy mass) is 0.01939773. The inverse log-cutoff response is **51.55242** times a log-portal perturbation plus 0.12476 times a log-heavy-mass perturbation. Doubling the number of integration steps changes the two cutoff secants by at most (2.93×10^{-10}).

At the held-out positive log-cutoff offset of 0.010000 and unchanged heavy mass, the inverse reconstructs 0.00999958. For that solution the actual and locally predicted light-mass log offsets are 0.00305558 and 0.00306554. The independently restored roots satisfy the light interval and endpoint checks. The nonzero portal dependence is numerically resolved even with the light mass free, but its relative amplification is large. For exactly fixed heavy mass, portal error scenarios of 0.1% and 0.3% produce illustrative linearized cutoff log half-widths of **0.05153 and 0.15443**. Those widths exceed the secant probe scale; they are not nonlinear confidence bounds or experimentally demonstrated precision.

Reproduce with `python experiments/2026-12-11-iter312/local_inverse.py`. [Full output](../../experiments/2026-12-11-iter312/output-inverse.txt).
