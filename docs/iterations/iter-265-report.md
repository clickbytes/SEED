# Iteration 265 · curvature across four lower-endpoint log intervals

Status: complete

All ten F1/F2 root solves passed the residual checks, and the 800-step run reproduced the three saved nodes. With 1600 RK steps the finite log slope of heavy mass with respect to endpoint scale falls from **1.083668** to **0.649624**, **0.459417** and **0.352862** across the equal-log subintervals. The corresponding Yukawa slopes are half these values, as expected from the fixed-light-mass seesaw conversion. The portal slopes stay within 0.018763–0.019341.

Doubling the RK steps changed the heavy-mass node values by at most 0.02551% and the adjacent heavy-mass slopes by at most 0.000942. The decreasing slope pattern is present at both resolutions, with changes between subintervals far larger than the observed step sensitivity. The portal slope spread is comparable to the portal step effect, so it does not support a comparable curvature claim. These are finite differences of conditional L11 solutions across the lower endpoint segment at one scalar mass, not continuum derivative or formal convergence bounds.

Reproduce with `python experiments/2026-12-11-iter265/quarter_nodes.py`. [Full output](../../experiments/2026-12-11-iter265/output-nodes.txt).
