# Iteration 376 / Probe 415 — wide-phase negative sign pairs

Status: complete

The continuous outward cover excludes a matched 3 meV common magnitude for `(−,−)` at every phase in `[256.25°,257.5°]`, on the original physical angular domain, with `r∈[.029,.0308]`, `s13²∈[.02135,.0222]`, exactly zero lightest mass and the original atmospheric union `[.002450,.002592]` eV². Separately, `(−,+)` has strictly larger magnitude in class 120 than in class 102 over the same physical angular and ratio domain. Its ordering requires no atmospheric scalar filter because both masses rescale by the same positive factor.

The interval reduction conditions the atmospheric angle on `|Uτ3|²=t`, using `s23²=1−t/(1−s13²)`. For `(−,−)`, mass equality at shared parameters requires equality of the electron complex phase cosine. The script covers both equal and conjugate phase directions using outward spectral and PMNS products, then checks the common nominal mass interval required by the atmospheric range. All 4,702 boxes closed, with 1,530 leaves cut by direction separation, 785 by scalar mass and 40 by the solar **angle**. There is no solar **splitting** filter. For `(−,+)`, 8,292 boxes closed, with 3,669 ordering leaves and 481 solar-angle leaves. The minimum guaranteed normalized ordering gap over the leaves is `7.72514916e−7 meV` at the `.002514 eV²` reference. This is a conservative certificate margin, not an estimate of the minimum physical gap.

Independent 314 Takagi evaluations yielded 18 numerical `(−,−)` roots, all outside the common scalar window, and 762 physical `(−,+)` comparisons, all with the certified ordering. Those controls are non-exhaustive. The interval cover itself left zero unresolved boxes. The two positive-102 sign pairs are not addressed here, so neither the known wide `(+,+)` scalar roots nor the outcome of full charged/quark completion is changed. These are model-kinematic statements, not statistical exclusions from NuFIT likelihoods.

Reproduce with `python experiments/2026-12-11-iter376/wide_signs.py` (NumPy and SciPy). [Full output](../../experiments/2026-12-11-iter376/output-wide-signs.json).
