# Iteration 7 plan (2026-12-06): magnitudes, pooled signs, documentation pass

Branch `iter-07`. Rules written before the runs.

| Node | Rule | Gate |
|---|---|---|
| 7T1 magnitudes | first ionisation energy of Z = 1..54 as 13.606 eV x Zeff^2 / n*^2, Zeff from Slater's rules applied to the Madelung configuration (outermost subshell by n + 0.8 l), n* = 1, 2, 3, 3.7, 4.0 for n = 1..5. Zero fitted parameters. Compare ranks and signs of change with the data and with a control that uses Zeff = Z - (Z-1)*0.35 ... no: control = Madelung sign rule from iter 6 | Spearman rho >= 0.9 on 54 elements; sign-of-change accuracy above 80% and above the iter-6 rule on the same transitions |
| 7T2 pooled signs | sign of change of IE_k, k = 1..6, Z from k to 53, using the iter-6 frozen rule applied to the ion's electron count Z-k+1 | pooled accuracy >= 80% and above the 95th percentile of random drops at the same rate |
| 7T3 exceptions | list configurations where Madelung is wrong for Z <= 54 (Cr, Cu, Nb, Mo, Ru, Rh, Pd, Ag) from the literature and check whether a half-filled/filled-subshell stabilisation rule orders them. Reported, not gated | table |
| 7T4 docs | one summary page `docs/summary.md`; roadmap, verdicts and README updated | exists |
