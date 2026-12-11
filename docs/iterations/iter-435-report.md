# Iteration 435 · independently reproduced equal-cutoff threshold pair

Status: complete

At fixed light mass 0.051218963 eV, heavy mass (4.073467×10^{13}) GeV and common cutoff (8.794054280×10^{18}) GeV, the independent hybrid solve at 1600 event-aware RK steps returns:

| Branch | Scalar threshold (GeV) | Portal |
|---|---:|---:|
| Before turning | 1200.53117323 | 0.0573085008880 |
| After turning | 2998.43648472 | 0.0588401798776 |

Both use the natural seesaw threshold with no heavy-mass override and independently satisfy F1/F2. The largest direct endpoint residual is (5.78×10^{-18}). A displaced-start forward fit at each recovered scalar and common cutoff reproduces both its portal and heavy mass. The hybrid solver reports status 5 on both starts, so acceptance rests on verified residuals, the correctly ordered branches and the forward replay, rather than optimizer exit status.

The portal gap is **0.0015316790**, a **2.67269073%** contrast relative to the lower value. The contrast is 2.67266343% at 400 steps and 2.67268912% at 800 steps. The 800-to-1600 relative changes are below (2.81×10^{-7}) for either scalar and (8.00×10^{-9}) for either portal. The observed numerical shifts are negligible compared with the separation of these two roots. The controls share the archived equations and threshold model, so they do not estimate theoretical uncertainty or give a global count of such roots.

Reproduce with `python experiments/2026-12-11-iter435/reproduce_pair.py`. [Full output](../../experiments/2026-12-11-iter435/output-pair.txt).
