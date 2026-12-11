# Iteration 353 · reactor edges under atmospheric-scale changes

Status: complete

At fixed solar splitting 7.50×10⁻⁵ eV² and |M_ee|=3 meV, the two selected atmospheric splittings 0.002503 and 0.002530 eV² yield lower phase edges 256.15351929° and 256.22595805°, and upper edges 259.05667671° and 259.33784298°. Changes across the two inputs are 0.07244° at the lower edge and 0.28117° at the upper edge. This atmospheric perturbation changes both the common normalization and the ratio.

All four exact reactor edges pass the full numerical replay, with the original reactor gate saturated analytically. The four inward points pass with positive margin. This applies to the tested branch and two scale choices only, and is not a continuous fit region.

Reproduce with `python experiments/2026-12-11-iter353/atmospheric_edges.py`. [Full output](../../experiments/2026-12-11-iter353/output-atmospheric-edges.txt).
