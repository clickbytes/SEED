# Iteration 226 · audit of FOUNDATION and forecast dependencies

Status: complete

The reported F1 components combine to 0.481352 GeV, consistent with the quoted 0.48 GeV. The recorded endpoint and tangency estimates differ by 0.196 GeV, about 0.408 of the quoted F1 uncertainty. These estimates come from the project records. This audit checks their arithmetic and provenance rather than independently repeating the renormalization-group integration.

E1, E2 and E14 share the F1 condition and top/strong-coupling dependencies. E16 and E17 can share beam exposure and mixing inputs, so joint analysis requires their covariance or qualifying disjoint evidence. E18 needs its separately registered direct isospin analysis. The audit makes no new observation claim.

Reproduce with `python experiments/2026-12-11-iter226/control226.py`. [Full output](../../experiments/2026-12-11-iter226/output-audit.txt).
