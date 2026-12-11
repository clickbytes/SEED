# Iteration 244 · lower-z robustness of the catalogue mask

Status: complete

The analytic mask retains exactly 216 discrete combinations at both the original floor 0.13 and the preregistered extension to 0.12. The larger continuous domain still has to be searched for feasible solutions. It does not need new discrete strata within the other recorded input bounds.

| Exclusion | Original sufficient bound | Refined sufficient bound |
|---|---:|---:|
| Smaller-root z for (3, 9/2, 1/6) | 0.082294 | 0.075801 |
| Smaller-root z for (3, 6, 1/6) and (9/2, 9, 1/6) | 0.123441 | 0.113701 |
| Critical floor for negative-mirror exclusion | — | 0.051006 |

In the original enclosure the coarse 0.123441 ceiling was insufficient at the new 0.12 floor. A 64×64 subdivision in the transformed CKM variables bounds the affine functions p and x on each cell by their four corners, with outward floating-point guards. The cellwise bounds are propagated through H₁₁ and Re H₁₂ and applied to the vertex inequality of 220. The model uses the unchanged r_d interval and the maximum ratio over all cells and signs. The strongest smaller-root ceiling is 0.1137003013. For the negative mirror the 210 inequality only weakens from a minimum bound of 5.6107566 to 5.1648590, still above the mixing limit 2. The 212 exclusion of opposite-sign roots for unequal x and y coefficients uses only the positivity of z, and the equal-coefficient trace exclusions use Q independently of z.

The sufficient floor for the complete original mask is strictly above 0.1137003013 under the other unchanged input limits. This rounded threshold is a guarantee from the new enclosures. Floors at or below it require further bounding and may still exclude the same branches. The 2,048 deterministic points per sign checked agreement with the mirror bound at both floors and the smaller-root enclosures.

Reproduce with `python experiments/2026-12-11-iter244/robust_mask.py`. [Full output](../../experiments/2026-12-11-iter244/output-mask.json).
