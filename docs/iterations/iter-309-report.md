# Iteration 309 · sampled fixed-phase reactor corridor

Status: complete

The original model gates pass for both alignments at four additional reactor coordinates: 0.02135, 0.02180, 0.02200 and 0.02220. The first three pass both one-error marginal splitting rectangles, whereas 0.02220 passes IC24+JUNO only at that width. The sampled 120 gate ranges from 0.99329 to 0.99884 at the four successes. All pairs share δ=255°, r=.0297 and |M_ee|=3 meV, with their atmospheric angle and splittings computed at each reactor coordinate.

At 0.02115, the original reactor gate alone excludes the point in both alignments: its target is 0.02248 with gate half-width 2×0.00057=0.00114, which permits reactor values no lower than 0.02134. The observed gate of 1.16667 equals that reactor residual. This is a fixed-input bound, not a local solver failure. No continuous feasibility, statistical joint confidence, or model preference is claimed at the passing coordinates.

Reproduce with `python experiments/2026-12-11-iter309/corridor.py`. [Full output](../../experiments/2026-12-11-iter309/output-corridor.txt).
