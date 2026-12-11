# Iteration 432 report · alternate fixed-target operator screen

Status: complete

Probe 471 tested the archived 325 crossing at phase 256.25°, solar and atmospheric splittings \(0.000075\) and \(0.002514\,\mathrm{eV}^2\), reactor \(\sin^2\theta_{13}=0.0214154159920\) and atmospheric \(\sin^2\theta_{23}=0.4486730419632\). The branch-aware finite screen covered 29 scale classes, two alignments, four up-sign pairs and two orientations. The 464 charts each received 128 seeded coordinates and six verified archive anchors, for 62,176 evaluations, followed by 58 refinements with independent replay.

All 16 coarse passes and both verified exact-target endpoints used \((3,9/2,1/6)\). The two final gates were 0.9810894167 (102) and 0.9905106692 (120). The lowest attempted alternative scores were 1.94956674 for \((9/2,2,1)\) in 102 and 1.45854995 for \((9/2,3,2/3)\) in 120. Both had negative original chart margins and solver non-success. They are neither witnesses nor lower bounds.

The main operator remains the strongest attained candidate at this nearby different target, but the result is a finite screen, not proof that the 420 exclusions carry over or that this operator is unique here. No evidence increment.

Reproduce with `python experiments/2026-12-11-iter432/alternate_target_screen.py`. [Full output](../../experiments/2026-12-11-iter432/output-alternate-target-screen.txt).
