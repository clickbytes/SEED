# Iteration 211 — Majorana-mass profile for (3, 9/2, 1/6)

## Procedure

Followed the preregistered [`iter-211.md`](../../../../docs/iterations/iter-211.md): started from the best refined iter209 witness for each alignment, retaining its signs, mirror and quadratic root. Used the iter206 Q-conditioned evaluator, original joint gate, neutrino-mass normalization and 80×240 differential evolution settings. Reached both CP half-circles (δ below/above 180°) at exact matching and over the bounded relative-phase interval |η|≤2°. For each reached half/scope, searched both mββ directions with seeds 21101–21102. The independent holdout was always given the reconstructed `physical_inputs` returned by the forward model, not the conditioned coordinates. All reported extrema pass gate ≤1 and were re-evaluated in the result-writing run.

## Results

Each of the eight alignment × CP-half × phase-scope reach searches returned two feasible fits. Attained mass ranges:

| Alignment | CP half | Exact η=0 | |η|≤2° |
|---|---:|---:|---:|---:|
| 102 | δ<180° | 2.879–3.189 meV | 2.879–3.188 meV |
| 102 | δ>180° | 2.892–3.189 meV | 2.882–3.188 meV |
| 120 | δ<180° | 2.409–3.258 meV | 2.411–3.252 meV |
| 120 | δ>180° | 2.409–3.091 meV | 2.409–3.142 meV |

In iter207, the pooled trained-component envelope was 2.4086–3.1892 meV. By alignment and branch, former 102 envelopes were 3.014–3.189 meV (δ<180°, cap 2°) and 3.027–3.189 meV (δ>180°, cap 2°); former 120 envelopes were 2.409–2.785 meV and 2.409–2.769 meV respectively. The new class reaches below the former 102 lower envelope and above the former 120 upper envelope. It also provides feasible values inside the former separation gap (for example 102/δ<180° reaches 2.879 meV; 120/δ>180° reaches 3.091 meV). The iter207 pooled envelope is therefore not a complete envelope for the expanded catalogue. This is a finite-search result and does not establish global extrema or universal coverage.

## Reproduction

From `D:\Git\physics\SEED\out\seed-flavour-rl`, run:

```powershell
rtk proxy python experiments/2026-12-11-iter211/profile_newclass.py
```

The script overwrites `experiments/2026-12-11-iter211/results.json` and prints the output path, prior/new envelopes, per-case comparisons, feasible fit counts and reached extrema. It uses no external services and assigns no new independent confirmation or seal.
