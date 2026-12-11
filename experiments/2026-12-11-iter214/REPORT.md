# Iteration 214 — independent checks and common-mass witness

## Independent check of iter211 extrema

Applied the iter204 reconstruction independently to the exact-η=0 witnesses that extended the prior bands: the lowest 102 result and highest 120 result. Takagi reconstruction reproduces (m_{\beta\beta}) to <(10^{-14}) meV, the original gate to <(3\times10^{-14}), with Takagi off-diagonal residuals below (3\times10^{-16}) and PMNS unitarity residuals below (2\times10^{-15}). Both witnesses use the iter197 real-heavy-mass sign branch; the total determinant phase is zero after that branch choice.

| Alignment | Iter211 witness | Gate | Independent (m_{\beta\beta}) |
|---|---:|---:|---:|
| 102 | seed 21102, δ<180° | 0.999471 | 2.879067 meV |
| 120 | seed 21102, δ<180° | 0.999841 | 3.257712 meV |

The detailed invariants are in `independent-extrema-results.json`.

## Fixed target test

Before the search, fixed target (m_{\beta\beta}=3.000\,\mathrm{meV}), exact η=0, both alignments, and both CP half-circles. Each alignment/half search started from that alignment’s best refined iter209 fit and used the iter206 Q-conditioned evaluator, gate ≤1, population 80, 240 generations, seeds 21401–21402. The objective minimized absolute distance to the fixed target among valid points satisfying the gate and the requested CP half. Each returned best point was then checked using the separate iter204 Takagi invariant and model reconstruction.

| Alignment | CP half | Reached (m_{\beta\beta}) | Residual to target | Gate |
|---|---:|---:|---:|---:|
| 102 | δ<180° | 2.99999957 meV | 0.00000043 meV | 0.916473 |
| 102 | δ>180° | 3.00000179 meV | 0.00000179 meV | 0.983332 |
| 120 | δ<180° | 3.00000065 meV | 0.00000065 meV | 0.823857 |
| 120 | δ>180° | 2.99999996 meV | 0.00000004 meV | 0.969320 |

So the model can attain the same fixed mass in both alignments and both CP halves under exact matching. This is a finite numerical witness result, not a proof of a continuous exact equality or an experimental degeneracy statement.

## Reproduction

From `D:\Git\physics\SEED\out\seed-flavour-rl`:

```powershell
rtk proxy python experiments/2026-12-11-iter214/independent_extrema_audit.py
rtk proxy python experiments/2026-12-11-iter214/common_mass_target.py
```

The first command overwrites `independent-extrema-results.json`; the second overwrites `common-target-results.json`. Each prints its output path and verification summary. All new code and results are confined to this iteration folder.
