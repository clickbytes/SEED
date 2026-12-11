# Iteration 261 · independent solar and atmospheric splitting stress

Status: complete

The fixed-central-angle lower branch can reach 3.000 meV within each **broad three-error rectangle**, without changing the original ratio cap. The saved 120 controls reach 3.000 meV under direct rescaled Takagi reconstruction at solar splitting 7.76191395443×10⁻⁵ eV² and atmospheric splitting 0.00252010193326 eV². Both use rν=0.0308, heavy mixing below the cap and independently reconstructed original dimensionless gate scores 0.983528 and 0.953942.

The broad independent rectangles enlarge the initial kinematic ratio range to about [0.02754630, 0.03202934] for IC23 and [0.02771739, 0.03208164] for IC24. The experiment separately reruns the intersection with the original [0.0290, 0.0308] range. All following table endpoints are conservative outward decimal bounds for the coupled calculation, which enforces solar splitting = rν × atmospheric splitting in each of 4,096 interval cells. The table allows the full ratio range implied by each rectangle. The full output also includes the retained-ratio results.

| Atmospheric input / width | Equal-sign enclosure (meV) | Opposite-sign enclosure (meV) |
|---|---:|---:|
| IC23 / one quoted error | [2.94638038, 2.98668239] | [3.45768607, 3.50447566] |
| IC24 / one quoted error | [2.94400872, 2.98376008] | [3.45474031, 3.50082710] |
| IC23 / three-error rectangle | [2.90453996, 3.02666448] | [3.40899863, 3.55087898] |
| IC24 / three-error rectangle | [2.90373647, 3.02358748] | [3.40800539, 3.54701973] |

Both one-error rectangles exclude the entire 2.999–3.001 meV target at exact central angles, even with the ratio extension. The opposite-sign branch remains separated in all four rectangles. The looser uncoupled ratio/normalization rectangles overlap the target in the one-error case because they combine extrema that cannot come from the same two physical splittings.

The atmospheric marginal ranges are from the archived [NuFIT 6.1 provenance](../../experiments/2026-12-11-iter258/nufit61_provenance.json). The solar estimate and quoted error come from the [first JUNO oscillation result](https://www.nature.com/articles/s41586-026-10538-z). Rectangles formed from these numbers are stress domains. They provide no statement about a joint confidence region after constraining the mixing angles or about statistical independence of these measurements.

Reproduce with `python experiments/2026-12-11-iter261/rectangles.py`. [Full output](../../experiments/2026-12-11-iter261/output-rectangles.txt).
