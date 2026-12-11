# Iteration 319 · interval exclusion of same-sign scalar-scale crossings

Status: complete

Both equal-intrinsic-sign alignment pairs are excluded at exact phase 255° and common mass 3 meV over the continuous reactor domain [0.02135,0.0222], original ratios [0.029,0.0308], and the original atmospheric and solar angle gates, if the common atmospheric splitting must be inside either rounded NuFIT normal-ordering scalar three-sigma interval. Their union is [0.002450,0.002592] eV². Since the lightest mass is zero and fixed r, angles and phase give mass scaling by the square root of the atmospheric splitting, this union translates to an allowable mass band [2.95451631687,3.03893106879] meV at the reference scale 0.002514 eV².

The outward interval cover visited 5,581 boxes. E17 solar feasibility removed 197 leaves, and the requirement that both masses and the allowable band have a common intersection removed 2,594 leaves. The deepest refinement was 30 and no boxes remained unresolved. The E17 enclosure uses monotonicity in the solar coordinate throughout its gate, as the derivative exceeds the positive factor atm − (1−atm)×reactor for solar < 1/2 and negative cosine. The mass enclosures use the spectral moments of 252, 253 and 269 with exact-sign trigonometric expressions at 255°. The second real root for the 102 squared heavy mass was checked to require cosine below −1 on every evaluated physical box. If the intrinsic radicand is partly nonphysical, the nonnegative portion is retained so the pruning stays conservative. Twenty-eight archived 314 masses were also enclosed, and each fell outside the allowable band.

The continuous certificate applies to the equal-sign alternatives that erased the signed CP difference in 314. It leaves the opposite-sign branches, changes of target mass or phase, and any differently fitted external ranges to separate analysis. It concerns a necessary scalar constraint and gives no joint likelihood or model preference.

Reproduce with `python experiments/2026-12-11-iter319/certify_same_sign.py`. [Full output](../../experiments/2026-12-11-iter319/output-certificate.json).
