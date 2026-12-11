# Iteration 292 · quark-side matching of common-neutrino pairs

Status: complete

Across the five original matched-sign pairs, the largest normalized difference in |Vus|, |Vtd/Vts| and unitarity α runs from 0.13869 to 0.15178. The corresponding α contrasts (102 minus 120) range from −0.549° to −0.589°. The held-quantity normalization uses the original gate widths, so these numbers are differences in units of fit tolerance.

All six local minimax fits pass independent original-gate, inverse-chart and Takagi verification with the exact common neutrino inputs preserved. The smallest attained largest normalized difference is **0.08375444** at rν=0.0297 with common signs (+,−). The differences 102 minus 120 are −0.000213574 for |Vus|, +0.000529710 for |Vtd/Vts| and −0.454379° for α. The same point gives +0.423807° for γ, about 1.55×10⁻¹⁴ for md/ms, and −0.262593 in Q. The independent physical gates are both just below 1. The solver reached its iteration limit on that fit, and the recorded difference is an attained value rather than a lower bound. An inward 10⁻⁸ feasibility margin keeps the replay away from floating-point false passes at the original boundary.

For the best verified fit the heavy-mixing ratio differs by −0.0235772, with 1.97642275 and 1.99999998 for 102 and 120. It is not a fitted central value, but it does enter the imposed cap. No direct absolute heavy mass or separate measurable held-out coupling follows from this reduced fit alone. The genuine independent test would need a further observable and its model map fixed before fitting. The three primary quark quantities already participate in the gates.

Reproduce with `python experiments/2026-12-11-iter292/quark_pair.py`. [Full output](../../experiments/2026-12-11-iter292/output-quark-pair.txt).
