# Iteration 418 report · exact restart of six alternatives

Status: complete

Probe 457 rebuilt all 24 corresponding depth-14 survivor masks, reproduced their archive counts exactly, and checked that binary path decoding reconstructed the floating-point endpoints exactly. Only the surviving boxes were continued to depth 17 using the unchanged centered interval tests.

| Operator | Depth-14 counts in 102+, 102−, 120+, 120− | Depth-17 counts |
|---|---:|---:|
| \((3,1/2,3/2)\) | 731, 720, 708, 700 | 0, 0, 22, 22 |
| \((9/2,2,1)\) | 273, 280, 203, 204 | 0, 0, 0, 0 |
| \((6,1/2,6)\) | 98, 98, 382, 382 | 0, 0, 0, 0 |
| \((6,2/3,9/2)\) | 658, 656, 703, 693 | 0, 0, 0, 0 |
| \((6,3/2,2)\) | 352, 347, 485, 476 | 0, 0, 0, 0 |
| \((6,2,3/2)\) | 137, 133, 195, 205 | 0, 0, 0, 0 |

Five classes close entirely, bringing the cumulative total to **26 of 29 excluded** under the fixed input and projector-branch scope. The three not excluded are the original viable class, the strongest alternate from 403, and \((3,1/2,3/2)\) in 120 only. The last group's 44 boxes have common projected hulls approximately \(y\in[0.130000,0.150391]\), \(z\in[0.209297,0.218359]\), \(t\in[0.004682595,0.004759761]\), not an existence claim. The output preserves every path and the exact reconstruction metadata. No independent evidence increment.

Reproduce with `python experiments/2026-12-11-iter418/remaining_restarts.py`. [Full output](../../experiments/2026-12-11-iter418/output-remaining-restarts.txt).
