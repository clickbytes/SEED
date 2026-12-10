# Iteration 175 · two CSD2 alignments share one CP constraint

The [registered numerical control](iter-175.md) built 4,096 matrices for each CSD2 alignment. The largest errors across the rank-two, null-state and mixing controls were below 1.53 × 10⁻¹⁵.

The two alignment vectors are perpendicular to the same direction (2,−1,−1), as is A=(0,1,−1). The corresponding neutrino state is massless in this rank-two model and is state 1 under normal ordering. A charged-lepton rotation in the first two families leaves its tau component untouched, making |Uτ1|²=1/6 for either texture. This is a property of the specified low-energy reduction of the published model, prior to explicit running or additional charged-lepton rotations. [CSD2 matrices](https://arxiv.org/pdf/1808.09364).

At the normal-ordering NuFIT 6.1 IC24+SK best-fit angles, the invariant gives δ = 101.09° or 258.91°. Over a 41³ mesh of the three marginal three-sigma intervals, the branches span 61.74°–120.24° and 239.76°–298.26° in the mesh. All grid points give real solutions. Neither central solution equals the global best-fit phase of 212°. A likelihood test needs correlated data and the phase degeneracy must be kept. These existing-data results provide no independent confirmation. [NuFIT numerical table](https://www.nu-fit.org/sites/default/files/v61.tbl-parameters.pdf).

Policy comparison can count the common invariant once. Distinguishing the two alignments requires the remaining mass and mixing correlations after fitting the subordinate amplitude and phase. A fresh forecast requires an independent test and a declared treatment of the phase branches. Reproduce with `python experiments/2026-12-10-iter175/csd2_invariant.py`. [Full output](../../experiments/2026-12-10-iter175/output-invariant.txt).
