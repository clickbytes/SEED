# Iteration 350 · sensitivity of both reactor edges to solar splitting

Status: complete

At solar splitting 7.48×10⁻⁵ eV², the lower and upper reactor edges occur at 255.63193008° and 258.44544113°. At 7.52×10⁻⁵ eV², they occur at 256.74249824° and 259.93531541°. The lower edge shifts about 1.11° and the upper about 1.49° across the two targets. Atmospheric splitting and |M_ee| remain fixed at 0.002514 eV² and 3 meV.

All four exact reactor edges pass the full numerical replay, with the original reactor gate saturated analytically. The four inward points pass with positive margin. The two edges determine sampled boundaries for the tracked (+,−) branch, not uninterrupted intervals or an exclusion on other branches.

Reproduce with `python experiments/2026-12-11-iter350/moving_edges.py`. [Full output](../../experiments/2026-12-11-iter350/output-edges.txt).
