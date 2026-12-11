# Iteration 347 · transfer across solar splitting

Status: complete

After two Newton updates the implicit-tangent seed reaches the 10⁻¹⁰ meV threshold for all eight targets. The largest remaining residual is 5.19×10⁻¹² meV. After one update its residual is smaller than the archived-angle seed's at each target, with worst residual 5.91×10⁻⁷ rather than 1.91×10⁻⁴ meV. This comparison shares a two-update budget but the tangent uses extra evaluations at the archived point, reusable across both target values.

Six of eight refined kinematic points pass the full model gate for both alignments. The other two fail the reactor gate by requiring sin²θ13=0.0211261 at 256.55° and the higher solar splitting, or 0.0236783 at 258.55° and the lower solar splitting. The sampled boundary therefore moves with the solar target even on the same kinematic branch. The result gives no joint likelihood or continuous feasibility bound.

Reproduce with `python experiments/2026-12-11-iter347/transfer.py`. [Full output](../../experiments/2026-12-11-iter347/output-transfer.txt).
