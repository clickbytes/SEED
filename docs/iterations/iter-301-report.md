# Iteration 301 · endpoint-cutoff contrast across the full span

Status: complete

The six new event-aware fits and four saved endpoint controls passed the F1/F2 residual limit. Across all nodes, the 400-to-800-step relative shift of any root component is at most (2.49×10^{-9}). The largest checked endpoint residual is (4.75×10^{-17}).

| Log fraction of cutoff span | Portal κ | (y_N) | Heavy mass (GeV) |
|---:|---:|---:|---:|
| 0 (reduced Planck) | 0.06396271 | 0.17440199 | (1.843952×10^{13}) |
| 0.20 | 0.06436028 | 0.20755497 | (2.611638×10^{13}) |
| 0.50 | 0.06495546 | 0.23944457 | (3.475815×10^{13}) |
| 0.80 | 0.06554765 | 0.26198854 | (4.161129×10^{13}) |
| 1 (full Planck) | 0.06594090 | 0.27413158 | (4.555801×10^{13}) |

Across the span κ rises by 3.09%, (y_N) by 57.18%, and heavy mass by a factor of 2.471. The four finite log slopes of heavy mass decrease as 1.07858, 0.59052, 0.37176 and 0.28079. Portal slopes vary much less, from 0.01920 to 0.01854. At the sampled midpoint, the genuine heavy mass is 19.92% higher than the two-endpoint log interpolant while the portal is only 0.0173% higher. The extra sensitivity of heavy mass follows the squared Yukawa conversion at fixed light mass. These results concern the selected endpoint definition and scalar threshold.

Reproduce with `python experiments/2026-12-11-iter301/cutoff.py`. [Full output](../../experiments/2026-12-11-iter301/output-cutoff.txt).
