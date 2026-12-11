# Iteration 337 · upper reactor gate at fixed splittings

Status: complete

The upper original reactor gate is sin²θ13=0.02362. The continued (+,−) branch attains this edge at phase 259.16802544° with the same two fixed splittings and |M_ee|=3 meV. Both alignments pass the numerical forward replay with the reactor gate analytically exactly saturated. The two sampled interior phases, 259.07258431° and 259.14876833°, pass with positive margin. At 259.18736851° and 259.26561596° the reactor term alone exceeds unity.

Together with 332 this locates both sampled reactor-gate boundaries of this branch. It does not show uninterrupted attainment between them, exclude another branch or supply a statistical interval.

Reproduce with `python experiments/2026-12-11-iter337/upper_edge.py`. [Full output](../../experiments/2026-12-11-iter337/output-edge.txt).
