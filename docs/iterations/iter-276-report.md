# Iteration 276 · response curvature survives exact event placement

Status: complete

With exact threshold placement and 800 base RK steps, the same four finite log slopes of heavy mass are **1.083920**, **0.649494**, **0.459441** and **0.353132**. The largest change from the archived 1600-step slopes is 0.000271. The largest difference across event-aware 400 and 800 base steps is (3.48×10^{-9}). All ten roots pass the endpoint-residual checks. The archived strong curvature pattern therefore survives the numerical treatment of both thresholds.

The event-aware portal slopes also decline across the tested cells, from 0.019203 to 0.018716; the event-aware step variation is only (1.26×10^{-10}). This smaller trend was obscured by the recorded fixed-grid step sensitivity in 265. At the central node, event-aware refits give local log responses 0.01897914 and 0.26699559 for κ and Yukawa, with the corresponding heavy-mass response 0.53399117. The implicit-response check reproduces the coupling secants within (7.7×10^{-9}).

These are finite-grid and local numerical controls within the archived model. They do not address omitted threshold physics or provide continuum derivative enclosures. The script reuses the event implementation in [274](iter-274-report.md) and its sibling-checkout path argument.

Reproduce with `python experiments/2026-12-11-iter276/curvature.py`. [Full output](../../experiments/2026-12-11-iter276/output-curvature.txt).
