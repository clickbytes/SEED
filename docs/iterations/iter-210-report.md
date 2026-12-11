# Iteration 210 — Negative-cosine quark mirror

Status: complete

For each down-sign choice the negative-cosine quark mirror requires `||B||/|M| > 5.61` over the registered matching box, beyond the cap of 2. A lower bound follows from the trace and determinant of the Hermitian matching matrix, with entry and trace bounds propagated over the box. Numerical controls used 25,000 draws and 32 corners per sign. The result is a pruning rule for this matching box, independent of which lepton CP half-circle is selected.

Reproduce with `python experiments/2026-12-11-iter210/negative_mirror_bound.py`. [Full output](../../experiments/2026-12-11-iter210/output-negative-mirror-bound.json).
