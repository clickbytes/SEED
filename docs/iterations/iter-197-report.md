# Iteration 197 · the shared vectorlike extension misses the joint quark test

The [registered follow-up](iter-197.md) tested all four relative eigenvalue sign choices. CSD2-120 had feasible training points for every sign pair. No CSD2-102 training fit passed. None of the 32 joint fits passed after adding α, γ and |Vtd/Vts|. The best joint gate was **1.46050**, with acceptance at one. This is a minimax tolerance ratio, without a significance interpretation.

| Charm eigenvalue sign in the 120 branch | α reached in training-feasible fits | γ reached | Modulus ratio Vtd/Vts reached |
|---|---:|---:|---:|
| Positive | 77.94°–81.56° | 74.24°–78.17° | 0.22211–0.23198 |
| Negative | 97.91°–102.02° | 53.67°–57.48° | 0.18529–0.19540 |

These are extrema reached, pooled over both up signs within each charm sign. The measured mixing-plus-lattice reference is 0.207±0.001±0.003. Both profiled branches miss its two-width interval on opposite sides in this search. At the best joint compromise the ratio is 0.21514, and several of the original fit coordinates also exceed their tolerances. The old model agreement from 196 is still reproducible without the held-out tests. [Direct diagnostics](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-ckm-matrix.pdf).

The real heavy mass sign was chosen per branch to retain positive determinant; its sign does not change the projector. The tested ansatz remains tree-level only. Optimizer failure supplies no continuous exclusion. A next step can eliminate the factorized CKM phases analytically or bound the ratio to check whether the observed gap is structural. No data here are newly collected independent tests of a sealed forecast. No evidence bits were assigned.

Run `python experiments/2026-12-11-iter197/joint_quark.py`. [Full output](../../experiments/2026-12-11-iter197/output-joint.txt).
