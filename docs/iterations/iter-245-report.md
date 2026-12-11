# Iteration 245 · different sensitivities for the L11 portal and Yukawa

Status: complete

With the scalar threshold fixed, changing from the full to the reduced Planck endpoint lowers κ by 3.02–3.14% at the displayed roots. The union of the two rounding intervals is enclosed by a decrease of 2.88–3.31%. The corresponding Yukawa decrease is 35.97–37.45%, enclosed by 35.93–37.48%. At a fixed endpoint, changing the scalar threshold from (10^9) to (10^3) GeV instead lowers κ by 17.39–17.51%, enclosed by 17.25–17.65%, while increasing (y_N) by 0.66–3.05%, enclosed by 0.62–3.11%. The endpoints quoted for the rounding envelopes are rounded outward.

The rounded κ intervals for the sampled scalar thresholds have disjoint hulls ([0.05555,0.05745]) and ([0.06735,0.06955]), with a gap of 0.00990 even after pooling the three endpoint conventions. The (y_N) hulls overlap under the same pooling, although their bands at any fixed recorded endpoint separate by at least 0.00170. Thus κ separates the two sampled scalar choices uniformly over the tested endpoint conventions, while (y_N) responds much more strongly to the endpoint choice. This comparison concerns those six roots. It leaves continuous parameter identifiability and the observational accessibility of κ open. Rounding envelopes describe printed precision only.

The script uses the hashed L11 snapshot and parsed roots from [240](iter-240-report.md). The complementary heavy-mass conversion is checked in [243](iter-243-report.md).

Reproduce with `python experiments/2026-12-11-iter245/portal.py`. [Full output](../../experiments/2026-12-11-iter245/output-portal.txt).
