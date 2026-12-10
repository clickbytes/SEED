# Iteration 194 · continuous exclusion for the strict strong-CP extension

The [registered interval test](iter-194.md) excluded all four continuous cases: both CSD2 alignments with either sign of a real charged-lepton rotation. The entire retained quark and matching box gives tan θe≤0.093470. The certificate permits the larger sine interval [0,0.10], all neutrino phases via cos α∈[−1,1], and the entire splitting-ratio interval [0.0290,0.0308]. It drops the charged mass double-ratio constraint altogether, making the feasibility test more permissive.

| Alignment | Rotation sign | Boxes visited | Deepest dyadic level | Unresolved |
|---|---:|---:|---:|---:|
| 102 | − | 69 | 9 | 0 |
| 102 | + | 31 | 5 | 0 |
| 120 | − | 65 | 7 | 0 |
| 120 | + | 81 | 8 | 0 |

Each discarded box has at least one of the solar, reactor or atmospheric inequalities contradicted by its outward upper bound. The algorithm uses the two massive-state projectors inferred from the rank-two spectrum and verifies their squared mixing probabilities against direct SVD at 4,096 random points per case. The conclusion now covers the continuous reduced box and no longer relies on optimizer failures. It does not impose a probability distribution on input uncertainties.

This rules out the tested extension with a bare-zero QCD angle, an unmodified determinant relation and no compensating sector, within the defined low-energy CSD2 model and tolerances. It does not rule out CSD2 with a dynamical strong-CP mechanism or a different matching relation. Existing neutron limits motivate the restriction. No independent new measurement or evidence bits are assigned. Run `python experiments/2026-12-11-iter194/interval_cp.py`. [Full output](../../experiments/2026-12-11-iter194/output-interval.txt).
