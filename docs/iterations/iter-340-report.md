# Iteration 340 · resumed narrow-phase interval cover

Status: complete

The (−,−) intrinsic sign pair is now certified absent over the full 331 narrow phase band [254.9°,255.1°] with its continuous angle, ratio and reactor domain, common mass 3 meV and outer scalar atmospheric window. The (+,+) branch is still unresolved. The original 20 queued boxes from 331 were resumed in breadth-first order. The new budget of 180,000 visited boxes was used, pruning 4,424 leaves by E17 solar feasibility, 11,968 by direct normalized-interference separation, and 17,332 by mass-window separation. All 112,572 remaining boxes carry only the (+,+) branch.

The normalization uses the exact modulus of the tau spectral direction. For dimensionless larger eigenvalue l3 and ratio r, this modulus is (1−r)² l3³√r times the product of the tau second- and third-column probabilities. The common charged-angle factor adds a second factor of the tau second-column probability. Dividing by l3³ therefore leaves both real interference numerators with the same positive denominator. Twenty-eight archived mass controls agree with the resulting enclosures.

The residual boxes are contained in r ∈ [0.029,0.029675], atmospheric sine-squared ∈ [0.47775,0.47975] and reactor sine-squared ∈ [0.02135,0.02188125], distributed across all four phase quarters. The highest phase quarter contains 112,032 remaining boxes. The numerical interval endpoints and the full exact work list are retained. The complete same-sign exclusion remains limited to the exact 255° result of 319, with the narrower (−,−) claim extended by this round.

Reproduce with `python experiments/2026-12-11-iter340/resume_cover.py` using Python with SciPy. [Full output](../../experiments/2026-12-11-iter340/output-resumed.json) · [Remaining work list](../../experiments/2026-12-11-iter340/remaining-queue.json.gz).
