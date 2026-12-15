# UV-01–UV-04 — external session handoff (2026-12-14)

Status: **reported exploratory calculations, pending repository reproduction**. This note records results supplied in the preceding research session; original executable archives must be recovered, checked for provenance and rerun before promotion to repository findings. No claim of new physics, preregistration, or independent empirical verification. No existing sealed prediction is modified.

| Case | Reported result | Interpretation |
|---|---|---|
| UV-01 | Litim–Sannino four dimensionless couplings restricted to one local UV direction in a selected massless model | Known mechanism; model choice and structural parameter remain inputs |
| UV-02 | seven selected finite-field central cases retained mechanism at 433 order; at epsilon=0.1 stability margin changes sign across truncation prescriptions | bounded evidence and truncation warning, not global exclusion |
| UV-02 | symmetry-allowed scalar mass adds independent amplitude | audit all operators, not just dimensionless couplings |
| UV-03 | calibrated gY and yb, historical one-loop yt(173 GeV)=0.9654338 | retrospective conditional output, not mass or new prediction |
| UV-03 | recalibration of yb softens yt sensitivity to split gravity corrections; transition scale matters | separate fixed-input and refitted sensitivity; instantaneous beta zeros do not define trajectory |
| UV-04 | restricted H0, four calibrated inputs, two held-out historical reference couplings | failed scoped comparison |
| UV-04 | six H1 linear scalar-gravity scan points fail to remove discrepancy | finite scan, not exclusion of all gravity models |

Historical H0 two-loop comparison at mu=173.34 GeV:
- gY, g2, g3, yb calibrated; yt and lambda_H compared.
- yt: 0.988196 vs reference 0.936900 (+5.475%).
- lambda_H: 0.189333 vs reference 0.126040 (+50.216%).
- These are running couplings in a specified historical comparison, not direct mass measurements.
- H0 closure applies only to the stated effective ansatz. Do not generalize to asymptotic safety, FOUNDATION or sibling projects.
- No arbitrary fitting to rescue H0; reopen only with independent physical motivation and new discriminating observable.

Sources to recover and verify: Litim–Sannino arXiv:1406.2337; higher-order study arXiv:2307.08747; mass operators arXiv:2312.12128; Buttazzo et al. arXiv:1307.3536; original Eichhorn–Held gravity-matter publication and UV session archives. Record exact versions, equations, input hashes, commands and full outputs. The historical session reported separate implementations; this import has not rerun them.

## Import gate
1. Recover original archives and license/provenance; do not reconstruct missing data from summary.
2. Run reference and independent implementations; verify exact inputs, normalization, thresholds, residuals, tolerances and convergence.
3. Preserve failures and all scanned cases. Mark retrospective comparisons as such.
4. Only then add records to the existing findings and experiment indexes. Until then this note is a handoff, not a finding.

## Cross-reference, 2026-12-15 (imported run)
The imported run's `K22_as_higgs.py` and `K22b_as_higgs_nuisance.py` (3-loop running with the linearised matching of R08F, see [modular-flavour-phase3.md](modular-flavour-phase3.md)) repeat the lesson of UV-03: a transition-scale or boundary-condition verdict depends on the measured top mass and on alpha_s. With a free transition scale k_tr the chi2 for one degree of freedom is 7.3 (Mt = 173.34 ± 0.82), 8.8 (Mt = 172.57 ± 0.42) and 3.4 (the same with a 0.7 GeV scheme systematic), always with an alpha_s nuisance; without the nuisance 11.95 for the second case. At the natural scale M_Pl the verdict is 29 sigma. Status: reported, pending reproduction here.
