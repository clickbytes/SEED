# Iteration 255 · certified neighborhood and feasibility bracket

Status: complete

Adaptive outward interval enclosure excludes the original mass band [2.999, 3.001] meV throughout **85% of each original angular half-width** for alignment 120 and the entire original splitting-ratio interval. The equal-sign mass is bounded above by 2.998999819719 meV, and the opposite-sign mass is bounded below by 3.402010798213 meV. The gap at the lower branch is small but positive in the outward calculation. All angular cells were either certified by mass separation or ruled out by the E17 solar identity. The 85% calculation evaluated 13,729 boxes including split trials, leaving 1,291 separated leaves, 426 E17-empty leaves and no unresolved boxes. The 50% and 75% calculations also certified both branches.

The separately forward-verified primary 235 witness has an angular width requirement of approximately 0.892345322 times the original widths and mass 2.999000010 meV. Combined, these results bracket the minimum common width for reaching the original mass band as strictly greater than 0.85 and at most 0.892345322 (rounded upward). The upper bound is an attained physical witness close to the mass edge. The lower bound includes every original rν and does not rely on a charged fit. Both statements retain the original fixed normalization, rank-two alignment 120, charged 1–2 rotation and common width convention. No claim follows for different spectra or for relaxed mass-scale assumptions.

Reproduce with `python experiments/2026-12-11-iter255/adaptive.py`. [Full output](../../experiments/2026-12-11-iter255/output-adaptive.txt).
