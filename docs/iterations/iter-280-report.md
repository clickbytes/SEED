# Iteration 280 · common-input crossing curve and marginal stress tests

Status: complete

The reflected 277 kinematic crossing satisfies all four 261 splitting rectangles, including the two narrower one-error rectangles, and all four separately checked NuFIT angle and phase marginals. At the original atmospheric normalization 0.002514 eV² it gives solar splitting 7.43618073347×10⁻⁵ eV² and both masses 3.000 meV. At this common ratio, the normalization can vary across approximately [0.00251232427933, 0.00251567627933] eV² before one of the tested mass-window or splitting restrictions intervenes. This does not contradict exclusion at the different 105° central angles of 261.

The original ratio-interval scan attains the crossing throughout its 101 sampled values. The shared raw Dirac phase runs from 255.630863° to 256.034586°, and the mass at the original normalization runs from 2.972832 to 3.056623 meV. Near the 277 crossing, increasing rν by 0.001 changes the phase locally by +0.227445°, the mass at fixed normalization by +0.046740 meV, and solar squared sine by +0.00059649. These derivatives use centered differences and agree across the three steps at the reported precision.

| Atmospheric input / quoted width | Samples with common mass window and the tested marginals | Samples also allowing exactly 3.000 meV |
|---|---:|---:|
| IC23 / one error | 41 of 101 | 38 of 101 |
| IC23 / three-error rectangle | 40 of 101 | 39 of 101 |
| IC24 / one error | 39 of 101 | 36 of 101 |
| IC24 / three-error rectangle | 38 of 101 | 37 of 101 |

Each ratio rectangle has its own evenly spaced grid, so counts do not measure probabilities or compare relative likelihood. The tests use the published marginals as necessary cuts and the exact physical identity relating the two splittings. They do not reconstruct a joint likelihood or a charged-sector solution. Phase comparisons treat intervals periodically and identify the tested raw PMNS phase with the standard Dirac convention in the tables.

Reproduce with `python experiments/2026-12-11-iter280/crossing_curve.py`. [Full output](../../experiments/2026-12-11-iter280/output-crossing-curve.txt).
