# Iteration 170 · a CKM bound independent of breaking strength on the small-deformation branch

[Registration and derivation](iter-170.md) `7d2ec7b`, probe 209. [Code](../../experiments/2026-12-10-iter170/decay_bound.py), [JSON record](../../experiments/2026-12-10-iter170/output-bound.txt). Reproduce with `python experiments/2026-12-10-iter170/decay_bound.py`.

In the signed texture of Mondragón and Rodríguez-Jáuregui let each sector independently obey 0 ≤ delta ≤ (m2-m1)/m3. Arbitrary relative diagonal phases are allowed. The bound also requires |Vcb| ≥ 0.035. This is below the lower three-error edge of the direct exclusive determination used in the plan. The six common-scale M_Z Yukawa inputs were varied over simultaneous rectangular boxes; the algebra bounds the entire boxes irrespective of their unknown correlation.

| Marginal widths on each mass | Conservative upper bound on R=abs(Vub/Vcb) |
|---:|---:|
| 0 | 0.0566511 |
| 1 | 0.0578247 |
| 2 | 0.0590174 |
| 3 | 0.0602301 |

The three-error lower edges for the Lambda_b extraction and the separate Belle GGOU extraction are 0.0620294 and 0.0800. Both exceed the model bound. The remaining primary gap is 0.00180. The rectangular input boxes and separate measurement intervals define a compatibility screen, not a joint confidence level. The comparison uses the conventional low-energy CKM normalisation adopted in the flavour data; an unmodelled scheme or scale shift larger than this gap would matter. The earlier finite Z grid does not enter the bound.

Of 4,096 random independent mass, phase and deformation draws, 3,803 met the lower |Vcb| bound. Four central endpoint pairs supplemented them. The largest numerical identity error was 1.3e-15, and no admitted draw exceeded the final bound. The algebra, not the sampled coverage, extends to the continuum.

With the same three-width mass box, |Vcb| would have to be at most 0.02884 for this bound to reach the primary lower edge on the original branch. If the branch condition is weakened to delta ≤ kappa (m2-m1)/m3 in both sectors, the conservative bound first reaches the lower edge at kappa ≈ 1.45. No kappa up to 8 makes it reach the measured centre. An overlap of bounds would not exhibit a viable fit. This quantifies why merely increasing the original Z search budget cannot repair the discrepancy. Weaker four-zero hierarchies have been studied in the [literature](https://arxiv.org/abs/hep-ph/0212195). No claim of novelty or sealed prediction is made.
