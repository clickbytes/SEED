# Iteration 328 · checked inverses at four observation corners

Status: complete

The four corners combine log portal offsets ±0.001 and log light-mass offsets ±0.002 at fixed heavy mass (4.073467×10^{13}) GeV. In the narrow ±0.05 log scalar domain, all four local fits reached a scalar bound and missed the endpoint residual gate. The absolute λ residuals span (6.32×10^{-6}) to (1.26×10^{-5}). None hit the cutoff bound.

All four corners yield verified endpoint witnesses in the previously recorded broader scalar domain, with no bound contact. An independent forward refit reproduced the input portal and heavy mass. The largest restored absolute F1/F2 residual is (3.99×10^{-16}).

| Input to the RG inverse | Linear log-offset range over the four corners | Verified nonlinear log-offset range |
|---|---:|---:|
| Cutoff | [−0.0068064, +0.0068064] | [−0.0067903, +0.0068229] |
| Scalar threshold | [−0.0919083, +0.0919083] | [−0.0913552, +0.0924751] |

These nonlinear ranges correspond to cutoffs (8.775263×10^{18}) to (8.895539×10^{18}) GeV and scalar thresholds about 912693 to 1096886 GeV. The largest per-corner absolute difference between linear and nonlinear log offsets is (1.78×10^{-5}) for the cutoff and (5.67×10^{-4}) for the threshold. In this fixed model the local precision of the cutoff inversion and the much stronger sensitivity of the inferred scalar threshold are both borne out by direct roots. Four corners are not certified extrema of the continuous observation box, and the narrow misses are finite searches.

Reproduce with `python experiments/2026-12-11-iter328/corners.py`. [Full output](../../experiments/2026-12-11-iter328/output-corners.txt).
