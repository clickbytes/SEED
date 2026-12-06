# Iteration 6 plan (2026-12-06): frozen rule on new atoms, and a second observable

Branch `iter-06`. Rules written before the runs.

Data: `data/ionization/ionization-energies.json` (parsed from the English Wikipedia data page, which cites NIST/CRC; secondary source, kJ/mol, converted at 96.485). The recalled values used in iteration 5 differ from it by at most 0.026 eV for Z <= 36.

| Node | Rule | Gate |
|---|---|---|
| 6S2 frozen rule, held out | rule frozen from iter 5: a drop is predicted when the new electron starts a new subshell, or starts pairing in a subshell with 2l+1 > 1 (no s-pairing). Applied unchanged to transitions Z -> Z+1 for Z = 36..53 (first ionisation energy). No refits | >= 80% and above the 95th percentile of random drops at the same rate |
| 6S3 second ionisation energy | the same rule, applied to electron count Z-1 (the ion), predicts drops of the second ionisation energy for Z -> Z+1, Z = 3..35; the rule was frozen on first-IE data for the same electron counts, so independence is partial and is stated | >= 80% and above the 95th percentile |
