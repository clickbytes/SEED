# Iteration 209 — Widened operator catalogue

Status: complete

The fixed scan tested 896 strata × 2,048 draws at exact zero matching mismatch. It found 27 passing draws across three operator classes. The newly viable class is (3, 9/2, 1/6), with down signs (-1,+1) and the sampled positive-cosine mirror. Refined joint gates were 0.553763 (102) and 0.600869 (120) against the acceptance threshold 1. The independently reconstructed witnesses agree ([213](iter-213-report.md)). These results establish existence in this scope, not the relative probability or completeness of the classes. The new class invalidates the previously reached Majorana ranges as catalogue-wide bands ([211](iter-211-report.md)).

Reproduce with `python experiments/2026-12-11-iter209/widen_catalogue.py`. [Full output](../../experiments/2026-12-11-iter209/output-catalogue.txt).
