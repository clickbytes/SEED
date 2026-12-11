# Iteration 332 · phase at the exact reactor gate

Status: complete

For the registered (+,−) branch and fixed splittings, the analytical reactor edge 0.02134 occurs at phase 256.18217787°. Both alignments pass the numerical forward replay at the edge, with the reactor gate analytically exactly saturated. The first sampled interior phase, 256.19108251°, passes with original full gates about 0.9912281 for both. The two sampled phases on the lower side, 256.13805526° and 256.17330004°, fail from the reactor term alone. These points locate a local branch boundary and do not rule out other branches or disconnected attainable regions at lower phases.

Reproduce with `python experiments/2026-12-11-iter332/phase_edge.py`. [Full output](../../experiments/2026-12-11-iter332/output-phase-edge.txt).
