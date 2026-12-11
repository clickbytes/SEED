# Iteration 212 — Catalogue-wide root signs

Status: complete

In 24 of 29 classes, an upper bound on the constant term is negative for all four signed CKM boxes, so only one of the opposite-sign quadratic roots can give positive z. Two equal-coefficient cases fail the exact trace-ratio interval: their larger Q roots lie respectively in [11.47849,12.00409] and [8.61097,9.00307], outside [10.25,10.91]. The small branches are below 0.001. The three unresolved classes are (3,9/2,1/6), (3,6,1/6), and (9/2,9,1/6). Validation covers 25,000 random points plus corners per sign, and recovers six feasible witnesses from 206.

Reproduce with `python experiments/2026-12-11-iter212/interval_quadratics.py`. [Full output](../../experiments/2026-12-11-iter212/output-interval-quadratics.json).
