# Iteration 326 · continuous opposite-intrinsic-sign exclusion

Status: complete

For the intrinsic sign pair (102 −, 120 +), the 120 Majorana effective mass is uniformly higher than the 102 mass over the prescribed continuous 319 reactor [0.02135,0.0222] and ratio [0.029,0.0308] intervals with the original atmospheric and solar gates and E17. This conclusion holds both at exact 255° and over the closed phase band [254.9°,255.1°]. No atmospheric-scale filter was needed. With shared positive atmospheric normalization and zero lightest mass, both masses scale by the same positive factor, so no rescaling can cause equality.

| Phase range | Visited boxes | Pruned by solar gate | Pruned by 120 dominance | Unresolved | Lower gap at reference normalization |
|---|---:|---:|---:|---:|---:|
| 255° | 723 | 30 | 332 | 0 | 0.06781490 meV |
| 254.9°–255.1° | 723 | 26 | 336 | 0 | 0.05505900 meV |

The certificate uses the spectral moment enclosures of 319 but takes the negative intrinsic sign in 102 and the positive in 120. The finite phase band's trigonometric intervals follow from exact sine and cosine at 255° and the sine cubic-remainder and cosine quadratic inequalities for the ±0.1° shift. The interpolated phase is not restricted to its center during this proof. Sixty direct exact-center Takagi controls passed. Exact rational squaring independently confirmed outwardness of the published 319 mass-band endpoints 2.95451631687 and 3.03893106879 meV, and of the tighter floating enclosures used in that round.

Combining 326 and 319 certifies removal of three alternatives at exact 255° in the domain and scalar-scale conditions of 319. The two same-sign exclusions of 319 are still exact-phase results. This iteration does not extend them to the finite band or characterize the remaining (+,−) branch.

Reproduce with `python experiments/2026-12-11-iter326/certify_opposite.py` using Python with SciPy. [Full output](../../experiments/2026-12-11-iter326/output-opposite-certificate.json).
