# Iteration 311 · inward margin under both internal equalities

Status: complete

All nine independently replayed endpoints retain both internal equalities, exact common-neutrino inputs and a positive margin to the original gates and heavy caps. The starts included six 307 matched points and three archived 289 pairs that initially differed in the internal coordinates.

| Shared ratio | Best attained joint margin |
|---|---:|
| 0.0297 | 0.000202310106 |
| 0.0299 | 0.000710357691 |
| 0.0302 | 0.001450017056 |

The best pair at 0.0302 has common normalized ys about 0.55581091054 and heavy ratio 1.99709996589. Its reconstructed gates are 0.99854995797 and 0.99854998294, and its ys and heavy-ratio differences are approximately 5.3×10⁻¹³ and −2.2×10⁻¹². The solver reached its iteration limit at that endpoint. Independent forward reconstruction confirms feasibility and equality within the registered 10⁻⁸ tolerance.

Hence the near-cap points of 307 were a feature of that objective and starting slice, not required for local existence of simultaneous internal matches at these three ratios. The margins remain small, and only the recorded candidates have been verified.

Reproduce with `python experiments/2026-12-11-iter311/gate_margin.py`. [Full output](../../experiments/2026-12-11-iter311/output-gate-margin.txt).
