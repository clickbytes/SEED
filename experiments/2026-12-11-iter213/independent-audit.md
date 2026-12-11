# Independent audit of iter209 class witnesses

## Procedure

`independent_209_audit.py` uses the iter198 inverse geometry only to map each saved conditioned point to physical inputs. It then independently rebuilds the down and charged-lepton blocks, obtains the left rotations, and reconstructs CKM and Takagi PMNS. It checks CKM `J` through two independent quartets, obtains the reported CP phase from `J_PMNS` and the PDG modulus expression for `cos δ` from `|Uμ1|`, and calculates `m_ee` from the Takagi masses and PMNS electron row. It recomputes all gates from the target definitions and applies the iter197 real-heavy-mass branch convention for the determinant.

From the repository root, reproduce with:

```powershell
rtk proxy python out/seed-flavour-rl/experiments/2026-12-11-iter213/independent_209_audit.py
```

Machine-readable results are in `audit-results.json`.

## Results

The two iter209 refined witnesses with fitted rank below 1 both independently reproduce. Gate differences are below `9e-15`; phase and `m_ee` differences are below `1e-12`; the two CKM Jarlskog quartets agree within `9e-17`. Maximum Takagi off-diagonal and unitarity residuals are below `2e-15`. Both have negative quark orientation, so raw PMNS phases (`251.1918°`, `259.8739°`) map by the explicit orientation convention to reported phases (`108.8082°`, `100.1261°`). Their raw total determinant arguments are `180°`; applying the required heavy-mass sign `−1` to the complete heavy row (keeping `B/M` fixed) gives positive-real determinants with argument zero.

| Operator | Alignment | Seed | Gate/rank | `δ` | `m_ee` | `arg det` after branch |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `(3, 4.5, 1/6)` | `102` | 20902 | 0.5537633980 | 108.808168° | 3.129446 meV | 0° |
| `(3, 4.5, 1/6)` | `120` | 20902 | 0.6008690480 | 100.126091° | 2.628970 meV | 0° |

The first witness's shared gate is also 0.5537633980. For the second, the shared gate is 0.6001983852 and the held-out `|Vtd/Vts|` residual is 0.6008690480, which sets the joint gate. Iter209 scores valid points by gate only; its `root` field selects an analytic inverse root and is not a CP-half branch.
