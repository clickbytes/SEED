# Iteration 318 · internal matches at fixed atmospheric normalization

Status: complete

Both stored sign starts verify simultaneous matches of normalized ys and heavy-mixing ratio at each of the four 313 points. All eight solutions retain the common phase 255°, common mass 3 meV and fixed atmospheric splitting 0.002514 eV². The maximum absolute residual in the internal equalities is 2.06×10⁻¹². The original inverse-chart and independently rebuilt gates pass for both alignments in every retained pair.

| Reactor squared sine | Best attained joint margin | Example common normalized ys | Example common heavy ratio |
|---|---:|---:|---:|
| 0.02135 | 0.00668209916 | 0.5685108170 | 1.9866358017 |
| 0.02157 | 0.00541337336 | 0.5645459007 | 1.9891732533 |
| 0.02180 | 0.00389411566 | 0.5607762400 | 1.9922117687 |
| 0.02200 | 0.00245523537 | 0.5577394233 | 1.9950895292 |

These are positive interior margins at four verified points. The optimizers all terminated without reporting convergence, so the numbers are attained forward-verified margins and not global maxima or a proof for intervening angle values. Neither the shared normalization nor the shared heavy ratio is an independent measurement.

Reproduce with `python experiments/2026-12-11-iter318/fixed_normalization_internal.py`. [Full output](../../experiments/2026-12-11-iter318/output-fixed-internal.txt).
