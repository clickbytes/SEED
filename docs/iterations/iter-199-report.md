# Iteration 199 · other Clebsch choices recover joint vectorlike fits

The [registered catalogue search](iter-199.md) retained four quark-sign groups on one mirror. The common finite support comprised 1,425,408 points from 29 operator classes and both alignments. No grid point passed. With 6,144 queries per run, the uniform median best gate was 1.3530 and the RL median was 1.5567, with zero eligible runs in both. The policies faced the same quark mask and support.

The preplanned continuous refinement of the three closest grid components changed the physical feasibility result:

| Operator | Up signs | Alignment | Grid gate | Refined gate |
|---|---|---|---:|---:|
| (3,1/2,3/2) | (+,−) | 120 | 1.04387 | 0.93387 |
| (6,2/3,9/2) | (+,+) | 120 | 1.06405 | 0.91823 |
| (6,2/3,9/2) | (+,+) | 102 | 1.07570 | 0.92094 |

Gate one admits every selected coordinate. The best witness has α=85.217°, γ=69.809° and |Vtd/Vts|=0.212803. These entered the selection gate in this iteration. They are retrospective compatibility results. The earlier (6,2,3/2) fit supplied initial quark points. The charged-lepton block ranged over the published catalogue. The shared vectorlike extension keeps the full determinant real at tree level. Its radiative consistency and additional independent predictions remain open.

The finite-grid RL policies did not retrieve these solutions. Continuous refinement of the three leading exhaustive grid components did. Each accepted result is a numerical witness, without a claim that the full catalogue or continuous support has been exhausted. No evidence bits or sealed row are assigned. Run `python experiments/2026-12-11-iter199/catalogue_vectorlike.py`. [Full output](../../experiments/2026-12-11-iter199/output-catalogue.txt).
