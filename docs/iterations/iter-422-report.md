# Iteration 422 / Probe 461 — onset bracket audit

Status: complete

The audit completed; the proposed tighter bound remains unresolved.

The certified lower endpoint remains `259.3°`, and the independently replayed feasible point remains `259.3468090223°`. Exact fraction comparisons verified the outward atmospheric, solar and reference decimals, and strict interior splitting margins of the numerical witness. Both replayed masses remain within `1e−10 meV` of 3 meV. The archived 400 residual has exactly 78,596 equal-direction boxes and its outward projection matches the input used in 407 exactly.

A fresh replay on `[257.5°,259.3°]` starts from the original full angular domain. The conjugate branch closes in 51 visits. The equal branch leaves 3,847 boxes after 30,000 visits, but all four coordinates of their global projection lie inside the already certified 407 projection, checked mechanically. Thus the independent starting cover plus the smaller verified cover also close the original lower interval. The equal-direction endpoint bound uses interval-certified derivative signs and decimal intersection `DMA ∩ (DMS/r)` only.

In the new segment `[259.3°,259.34°]`, the conjugate branch closes in 47 visits, while the equal branch leaves 7,909 boxes after its 30,000 visits. The remaining tau projection is `[.5092188038307037,.5112135057484872]`. This is not a counterexample or a tighter exclusion. Both residuals are saved. The audit is restricted to the original kinematic model, including vanishing lightest mass and the specified scalar windows, not the full quark gates or likelihoods.

Reproduce with `python experiments/2026-12-11-iter422/audit_onset.py` (NumPy and SciPy, plus the 400 compressed residual). [Full output](../../experiments/2026-12-11-iter422/output-audit-onset.json) · [Extension residual](../../experiments/2026-12-11-iter422/remaining-259.3-259.34-equal_direction.json.gz).
