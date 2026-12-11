# Iteration 333 · conditional tangent rank of the common-input pairs

Status: complete

At the two independently replayed 329 pairs the normalized five-contrast Jacobian in eight inverse-Gram chart coordinates has numerical rank five. The singular values at 256.25° are approximately (429.933, 54.4326, 8.26108, 0.0982606, 0.01164083), and at 257.5° they are (458.470, 57.6101, 6.99567, 0.0910281, 0.00696163). The smallest singular values are nonzero and stable at both finer steps. At 257.5° the 102 chart coordinate near the upper limit uses the prespecified inward second-order derivative. Nonsingularity of the contrast map in these five directions does not establish exact matching of the starting contrasts within the physical domain.

The weakest left direction at 256.25°, in the order (normalized ys, heavy ratio, |Vus|, |Vtd/Vts|, α), has coefficients (0.001128, 0.000452, −0.274141, 0.576923, 0.769419) after the registered normalization. At 257.5° they are (0.001072, 0.000380, −0.266034, 0.560112, 0.784538). This identifies a nearly insensitive combination dominated by the three already-fitted CKM contrasts. It supplies a useful precision target for a conditional test rather than a new independent measurement.

Eight perturbations at 256.25° and four inward perturbations at 257.5° passed reconstructed original gates and exact common neutrino checks; the four outward perturbations at 257.5° lay outside the chart and were skipped. The largest linear prediction error among replayed steps is below 7.3×10⁻⁹ in the normalized contrast coordinates. The weakest-direction projections match the order of the expected linear movement, while the chosen kernel-direction projections remain below 1.9×10⁻¹². These results test local differential behavior only.

Reproduce with `python experiments/2026-12-11-iter333/pair_tangent.py`. [Full output](../../experiments/2026-12-11-iter333/output-tangent.txt).
