# Iteration 219 — add an atmospheric-angle target

## Result

Both iter215 starting points reached candidates satisfying all three targets at `η=0` and passing the original joint gate (`gate ≤ 1`).

| Alignment | Gate | `δ` | `mββ` | `sin²θ23` | Scaled `δ` residual | Scaled mass residual | Scaled angle residual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 102 | 0.7187914190 | 104.998845° | 3.000019396 meV | 0.446998675 | −0.011552 | +0.019396 | −0.013254 |
| 120 | 0.8955268183 | 104.991257° | 3.000117581 meV | 0.446987417 | −0.087427 | +0.117581 | −0.125832 |

All scaled residual magnitudes are below 1, so both candidates meet `δ=105.0° ±0.1°`, `mββ=3.000 ±0.001 meV`, and `sin²θ23=0.447 ±0.0001`.

## Independent check

For each candidate, the forward matrices were reconstructed from physical inputs. The PMNS matrix was recalculated with an independent SVD/Takagi decomposition; `δ` was checked from the Jarlskog invariant and the `|Uμ1|` modulus expression; `mββ` was recalculated from Takagi masses and the PMNS electron row; and `sin²θ23` was recalculated from the PMNS moduli. Independent scaled residuals agree with the optimizer's values to below `3e-11`. The two CKM Jarlskog quartets agree within `1e-14`; unitarity, Takagi, gate, and branch-adjusted determinant checks pass.

Both candidates use operator `(3, 4.5, 1/6)`, up signs `(-1, 1)`, mirror `+1`, inverse root `1`, and the iter215 branch. The heavy row sign is `−1`; after applying it, the full determinant is positive real with argument zero.

## Reproduction

From the repository root, using the project virtual environment:

```powershell
rtk proxy .venv\Scripts\python.exe out/seed-flavour-rl/experiments/2026-12-11-iter219/joint_atmospheric_target.py
```

The run used population 80, 300 differential-evolution generations, and seeds 21901–21903 per alignment, starting from the iter215 best candidates. Full trials and independent checks are in `results.json`.
