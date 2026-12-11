# Iteration 408 · constructive eμ equality without ee

Status: complete

At m1=5 meV and inherited phase displacements within 57°, the actual eμ radial intervals overlap at both fixed anchors. Choosing their midpoints produces explicitly equal eμ moduli of 5.64151 meV at 255° and 5.80389 meV at 257.5°. Reconstructed spectra retain the original squared splittings. This turns the inconclusive lower bound in 406 into an explicit example when the ee restriction is removed.

The two first-column phase solutions per alignment leave ee unequal in these constructed pairs. The smallest ee differences at the chosen eμ midpoints are 0.84600 and 0.51446 meV. This does not resolve equality of both moduli at any other eμ choice, and does not contradict the conditioned certificate 402.

Reproduce with `python experiments/2026-12-11-iter408/radial_overlap.py`. [Full output](../../experiments/2026-12-11-iter408/output-overlap.txt).
