# Iteration 329 · shared internal scales at released phase and fixed splittings

Status: complete

Both tested phases admit simultaneous normalized ys and heavy-ratio matches across 102 and 120, while retaining the fixed splittings 0.002514 eV² and 0.0000750 eV² and the exact common neutrino targets from 325. Both sign starts pass independent physical and inverse-chart replay at each phase. The largest attained absolute internal equality residual is 1.76×10⁻¹².

| Phase | Best attained joint margin | Example common normalized ys | Example common heavy ratio |
|---|---:|---:|---:|
| 256.25° | 0.009489330763 | 0.5781576210 | 1.9810213385 |
| 257.5° | 0.007180890664 | 0.5648561538 | 1.9856382187 |

The solver reached its iteration limit in all four fits, while the independent forward and inverse replays verify the points. The resulting margins are positive and apply to these sampled phases only. They are attained values and do not establish global maxima or continuity across the phase interval.

Reproduce with `python experiments/2026-12-11-iter329/released_phase_internal.py`. [Full output](../../experiments/2026-12-11-iter329/output-released-internal.txt).
