# Iteration 344 report · bounded continuation of five paired contrasts

Status: complete

Probe 383 started at the maximum-margin matched pair from 329 at each phase, preserving the exact shared neutrino inputs and the original physical inequalities. The objective was the maximum of the five absolute normalized 102−120 contrasts, in order (internal \(y_s\), heavy ratio, \(|V_{us}|\), \(|V_{td}/V_{ts}|\), \(\alpha\)). Their scales were 0.01, 0.01, 0.00255, 0.0063245553 and 6° respectively.

| Phase | Original maximum | Best verified maximum | Raw contrasts at best |
|---|---:|---:|---|
| 256.25° | 0.59126721 | 0.11230795 | (+0.00112308, +0.00112308, −0.000286385, +0.000710298, −0.608049°) |
| 257.5° | 0.19087965 | 0.09610937 | (+0.000961094, +0.000961094, −0.000245079, +0.000607849, −0.520820°) |

The unconstrained minimum-norm Newton steps from the 333 Jacobian have unit-chart infinity norms 1.7433 and 1.6983, greater than the full chart width. Bounded nonlinear steps did improve both pairs, but neither met the preregistered equality criterion of a max normalized residual below 10⁻⁸. In particular minimax improvement gave up the starting exact matches in \(y_s\) and heavy ratio. It is not a reduction in every component separately.

Both final solutions sit near a heavy-ratio cap on 102 (1.99999998) and a full gate cap on 120 (0.99999998). Direct physical reconstruction retained positive minimum feasibility slack of about 10⁻⁸ and chart residuals below 1.6×10⁻¹⁴. The largest common phase mismatch per branch was below 1.2×10⁻¹¹ degrees. The run demonstrates local improvement under the formal constraints but not robust interior matching. These computed endpoints are not global bounds on equality or separation. The three quark quantities were already fitted and the two internal quantities do not add empirical evidence.

Reproduce with `python experiments/2026-12-11-iter344/five_contrasts.py`. [Full output](../../experiments/2026-12-11-iter344/output-five-contrasts.txt).
