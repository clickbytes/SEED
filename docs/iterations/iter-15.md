# Iteration 15 plan (2026-12-06): description length instead of maximum error; one command for every experiment

Branch `iter-15`. Rules written before the run. Smoke check: for exact Kepler data the description-length ranking puts `n^(3/2)` first (by construction, shown in the run).

| Node | Rule | Gate |
|---|---|---|
| 15B1 MDL ranking | total bits = P * log2(rms relative residual) + 4 * (2 L - 1), L = leaves, P = points; rank all shapes by total bits (lower is better), scale fit. Apply to Balmer (P = 4), Kepler (P = 7), Moseley (P = 19) | MDL picks the textbook shape for Balmer and Kepler; for Moseley, report whichever it picks and the textbook shape's rank |
| 15B3 CLI | `seed experiments list` and `seed experiments run <name> [args]` | list is non-empty, running one script through the CLI works (tests) |
