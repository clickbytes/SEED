# Iteration 181 · continuous simultaneous fits recover CSD2-120

The [registered joint fit](iter-181.md) evaluated the quark mass ratio and the lepton angles at a common continuous point for the operator (6,2,3/2). Each seed independently found feasible points for both alignments. This corrects the interpretation of the prior grid projection: alignment 120 is feasible off-grid. A gate value at most one means every coordinate passes its stated tolerance.

| Alignment | Best gate | Folded δ reached | Effective mass reached |
|---|---:|---:|---:|
| 102 | 0.88595 | 92.67°–115.84° | 2.905–3.188 meV |
| 120 | 0.95210 | 88.04°–89.70° | 3.018–3.109 meV |

The complementary phase branches are 244.16°–267.33° and 270.30°–271.96° respectively. The effective masses overlap. The folded phase windows are provisionally separated by about 3°. Optimization results give feasible extrema reached, not proven outer bounds. Matching uncertainties could affect such a narrow gap.

One 120 feasibility witness uses down mass proxy angle 0.2241 rad, tan θd near 0.2016 and a mass-ratio point near the upper allowed edge. The exact coordinates, score, angles and mass of every witness are in the saved output. The checks independently reconstruct the double ratio from the charged-lepton singular values, verify the fitted neutrino mass ratio, and test the phase and effective mass. Running and matching uncertainties and any independent decision measurement are outside this calculation. No new prediction row or evidence score was booked.

Run `python experiments/2026-12-10-iter181/joint_fit.py`. [Full output](../../experiments/2026-12-10-iter181/output-joint.txt).
