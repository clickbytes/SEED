# Iteration 303 · internal strange normalization at common neutrino inputs

Status: complete

The internal strange normalization need not differ between the two alignments. Two independently replayed pairs at each of the three tested common-neutrino ratios match the larger down singular value within 10⁻⁸, while retaining the original physical and joint gates. The best replayed absolute differences are 8.76×10⁻¹⁰, 1.56×10⁻⁹ and 7.68×10⁻¹⁰, respectively. Equality here is the registered numerical criterion.

| Common rν | Attained normalized ys endpoints, 102 | Attained normalized ys endpoints, 120 |
|---|---:|---:|
| 0.0297 | [0.54319773, 0.61246562] | [0.55282785, 0.55354728] |
| 0.0299 | [0.54343697, 0.61205975] | [0.55318367, 0.55571859] |
| 0.0302 | [0.54379559, 0.61145747] | [0.55372218, 0.55892813] |

The overlap conclusion uses separately optimized pairs passing the stated equality tolerance. It does not infer a continuous physical interval just from sampled endpoints. In particular the 0.0587 difference between the selected 292 points, recorded in 300, is not forced when quark observables may vary within their original tolerances. The absolute high-scale normalization remains unspecified.

Reproduce with `python experiments/2026-12-11-iter303/normalized_scale.py`. [Full output](../../experiments/2026-12-11-iter303/output-normalized-scale.txt).
