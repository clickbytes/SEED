# Iteration 215 — simultaneous phase and mass target

## Result

The target pair is numerically reproduced at `η=0` in both alignments. Each candidate passes the original joint gate (`gate ≤ 1`), and both target offsets are inside the preregistered tolerances (`0.1°`, `0.001 meV`).

| Alignment | Seed | Gate | `δ` | `mββ` | Scaled `δ` residual | Scaled mass residual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 102 | 21503 | 0.7614357372 | 105.000515° | 3.000020775 meV | +0.005152 | +0.020775 |
| 120 | 21501 | 0.8750622507 | 105.001733° | 2.999986599 meV | +0.017334 | −0.013401 |

Both candidates use operator `(3, 4.5, 1/6)`, up signs `(-1, 1)`, mirror `+1`, and inverse root `1`. Each has `η=0`. Their maximum scaled target residuals are `0.020775` and `0.017334`, respectively.

## Independent forward check

The selected physical inputs were independently rebuilt into the down and charged-lepton blocks. CKM and Takagi PMNS were rediagonalized; the phase was checked from `J_PMNS` and the PDG modulus expression for `cos δ` using `|Uμ1|`; `mββ` was recalculated from Takagi masses and the PMNS electron row. The total joint gates reproduce to below `2e-14`; phase and mass reproduce below `2e-12`; the two CKM Jarlskog quartets agree below `7e-17`. Unitarity and Takagi residuals are below `9e-16`.

For alignment 102, the shared gate is `0.7326864798`; the held-out `|Vtd/Vts|` residual `0.7614357372` sets the joint gate. For alignment 120, the shared gate itself sets the joint gate (`0.8750622507`). The real-mass branch convention applies heavy-mass sign `−1` to the complete heavy row, preserving `B/M`; both reconstructed total determinants are positive real with argument zero. The raw determinant before that row sign has argument `180°`.

The orientation convention gives raw PMNS phase `254.999485°` for alignment 102 and `254.998267°` for alignment 120; the negative `J_q` orientation maps these to the reported phases near `105°`.

## Reproduction

From the repository root, using the project virtual environment:

```powershell
rtk proxy .venv\Scripts\python.exe out/seed-flavour-rl/experiments/2026-12-11-iter215/joint_target.py
```

The complete trial populations and independent forward checks are in `results.json`. The optimizer used 80 candidates, 300 differential-evolution generations, and seeds 21501–21503 per alignment. This is a numerical witness search, not an exhaustive proof of uniqueness.
