# Iteration 191 · one-loop SM transport preserves the sharp benchmark

The [registered calculation](iter-191.md) imposed the literal imaginary-entry texture at either of two high scales and refit the nine low-scale mass and modulus inputs on each signed branch. The largest relative input residual was 3.61×10⁻⁹. Doubling the integration steps changed α by less than 9×10⁻¹² degrees. The roundtrip error in the matrices was at most 1.07×10⁻¹². The fixed high-scale charged-lepton input introduced relative low-scale drift below 9.32×10⁻¹⁰.

| High boundary | α with positive charm eigenvalue | α with negative charm eigenvalue | Largest shift from exact MZ reconstruction |
|---|---:|---:|---:|
| 10¹² GeV | 88.92066°–88.92099° | 88.75272°–88.75305° | 0.01878° |
| 10¹⁶ GeV | 88.91689°–88.91722° | 88.75227°–88.75260° | 0.02255° |

The transported up (1,3) entry has magnitude 1.43×10⁻⁶–1.75×10⁻⁶ at MZ in the chosen weak basis. It is not a mixing angle or basis-invariant observable. The change in α under one-loop SM transport is small compared with the difference from the direct 84.1° central result. It also leaves the high-scale matching and higher-order uncertainty unassessed. The exact benchmark remains a possible target for a direct future test, with any model extension or threshold effects specified separately. [Running inputs](https://arxiv.org/html/2510.01312v2) · [Direct α](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-ckm-matrix.pdf).

Run `python experiments/2026-12-10-iter191/run_texture.py`. [Full output](../../experiments/2026-12-10-iter191/output-running.txt).
