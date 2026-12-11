# Iteration 364 report · original gates with exact common CKM

Status: complete

Probe 403 reversed the continuation in 362 at the second exact 317 target. The two modulus coordinates were common, so all nine CKM moduli and signed J matched by independent replay. The full original gates and heavy caps were imposed while the real and imaginary parts of the two charged projector off-diagonal entries were allowed to move. The objective was the squared norm of those four residuals.

Of twelve starts over the four archived positive-J pairs, **five** endpoints passed every original gate and the heavy cap. Seven terminal points with slight gate violations were excluded. No endpoint reproduced the original exact neutrino target. The smallest independently gate-verified off-diagonal residual norm was 0.0202908984, with full-projector maximum discrepancy 0.0174927157 and joint score 0.9999000314. At this endpoint, the limiting charged ratio on 102 was 10.250033 and the 120 heavy ratio was 1.9998000. Nevertheless independently reconstructed phases moved by +0.2790° and −4.7044°, with mass shifts of +0.00742 meV and −0.26529 meV respectively.

These are attained gate-compatible points with changed neutrino predictions, not witnesses at 317. The optimization does not establish a positive lower bound on the projector mismatch. The nearby rejected endpoints and non-success solver statuses were retained so that independent physical gate replay, rather than an optimizer label, determines which approximations count. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter364/gate_constrained_projection.py`. [Full output](../../experiments/2026-12-11-iter364/output-gate-constrained-projection.txt).
