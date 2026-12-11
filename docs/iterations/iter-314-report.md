# Iteration 314 · fixed-255° intrinsic-sign crossing audit

Status: complete

The original angle gates are solar sine-squared [0.2954,0.3222], atmospheric [0.438,0.502] and reactor [0.02134,0.02362]. The five selected reactor values, 73 ratio samples and 513 atmospheric samples give the following consecutive finite sign-change roots. Each root is independently refined at fixed sampled ratio and reactor value. Atmospheric normalizations correspond to equal mass 3 meV.

| Intrinsic signs (102,120) | Refined roots | Roots inside both NuFIT scalar screens | Signed electron invariant at roots |
|---|---:|---:|---|
| (−,−) | 140 | 0 | common sign and value |
| (−,+) | 0 | 0 | untested at a crossing |
| (+,−) | 365 | 271 | opposite sign, equal magnitude |
| (+,+) | 140 | 0 | common sign and value |

Same-sign branches do supply alternate matched-mass shapes, with matching signed invariants to 5.9×10⁻¹⁷ over the refined roots. The (−,−) atmospheric splitting required to normalize to 3 meV lies in 0.00363618–0.00386387 eV² at the observed roots. The (+,+) splitting lies in 0.00231414–0.00244296 eV². The former is above and the latter below the published three-sigma scalar intervals in both analyses. The five 305/309 paired points replay the (+,−) classification for thirty archived witnesses from 310. The separate 277 Takagi path reproduces 66 selected masses from the refined roots.

Only the (+,−) classification of surviving scalar-screen crossings was observed on this grid. The missing (−,+) brackets and lack of same-sign scalar hits are finite-grid results. Tangencies, unsampled ratios and reactor values, and charged completion for these new crossings remain outside this check.

Reproduce with `python experiments/2026-12-11-iter314/all_intrinsic_pairs.py` using Python with SciPy. [Full output](../../experiments/2026-12-11-iter314/output-intrinsic-pairs.json).
