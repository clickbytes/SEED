# Iteration 179 · the first fifteen coupled operator choices miss the CSD2 grid

The [registered reduced matching screen](iter-179.md) tested 15 published Clebsch triples and 4,225 quark input points per triple. Exact matrix singular values independently validated the mass double ratio. Three triples had some points in the band Q=[10.25,10.91].

| (cx, cy, cz) | Quark points passing Q | Charged-lepton angle at passing points |
|---|---:|---:|
| (3, 1/2, 3/2) | 49 | 2.5077°–2.5367° |
| (6, 1, 3) | 49 | 2.5077°–2.5367° |
| (6, 3/2, 2) | 1,892 | 3.5311°–3.8262° |

The first two triples give identical angles and double ratios because one charged-lepton block is twice the other. The acceptable CSD2 102 grid spans 4.8701°–6.3025° in this angle. The 120 grid spans 5.4431°–7.1620°. None intersects a passing operator envelope. Thus the quark–lepton relation changes the answer obtained by leaving the charged rotation free in the successful reduced neutrino scan.

The first five table rows and the finite meshes limit the result. It does not exclude other triples, continuous configurations between the samples, or a full matching fit. Operator structure and Q make a useful mask for a subsequent RL run, with algebraically equivalent triples counted once and any matching freedom charged explicitly. [Original table and model](https://arxiv.org/pdf/1808.09364#page=20).

Run `python experiments/2026-12-10-iter179/operator_screen.py`. [Full output](../../experiments/2026-12-10-iter179/output-operators.txt).
