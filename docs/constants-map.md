# Map of dependencies among constants (iterations 103-106)

What follows from what, and whether the relation closes against measurement. Labels: **convention** (fixed by the SI definition, 2019), **by construction** (imposed by the CODATA adjustment; no test), **closes** (independent measurements agree, < 2 sigma), **tension** (2-5 sigma), **does not close** (>= 5 sigma), **proposed** (holds numerically, no theory). Numbers: [iteration 103](iterations/iter-103-report.md).

```mermaid
flowchart TD
    SI[Exact by SI: c, h, e, k_B] --> AT
    A[alpha ~ 1/137] --> AT[Rydberg, Bohr radius, Hartree, r_e, epsilon_0, mu_0<br/>by construction]
    ME[m_e] --> AT
    A -.->|Rb vs Cs recoil: 5.5 sigma<br/>does not close| A
    A --> GE[electron g-factor<br/>QED: tension 2.2 to 3.9 sigma with recoil values]
    A --> RUN[alpha at M_Z = 1/127.93<br/>closes: leptons computed, hadrons measured]
    AS[alpha_s] --> MP[proton mass ~99% from QCD dynamics<br/>lattice QCD, percent level]
    SW[sin2 theta_W] --> MW[M_W from SM fit<br/>closes without CDF II; CDF II 4.5 sigma]
    A --> MW
    ME --> K[m_tau from Koide<br/>closes 0.9 sigma, no theory]
    MM[m_mu] --> K
    A -.->|SM: does not close, 77 sigma<br/>SUSY 1-3 TeV: would close| AS
    SW -.-> AS
```

## Edges

| child | parents | label | number |
|---|---|---|---|
| R_inf, a_0, E_h, r_e, lambda_C, mu_B, epsilon_0, mu_0 | alpha, m_e, exact SI constants | by construction | all within 0.04 sigma |
| Stefan-Boltzmann constant | k_B, h, c | convention (exact) | 0 |
| alpha (three routes) | electron g-2 with QED; Rb recoil; Cs recoil | **does not close** between Rb and Cs | 5.5 sigma |
| M_W | M_Z, alpha, G_F, m_t, M_H via SM fit | closes without CDF II; tension with CDF II | 0.9 / 4.5 sigma |
| muon anomaly | SM with hadronic input | tension in PDG 2024; agreement with the 2025 lattice-based prediction | 3.2 sigma (2024) |
| m_tau | m_e, m_mu (Koide) | proposed, closes | 0.9 sigma |
| alpha-hat(M_Z) | alpha(0), lepton masses (computed), hadronic vacuum polarisation (measured) | closes ([iteration 104](iterations/iter-104-report.md)) | 127.931 vs 127.930 ± 0.008 |
| alpha_s | alpha, sin^2 theta_W via running to a common scale | **does not close in the SM** (Delta -4.9, 77 sigma); proposed with supersymmetry at 1-3 TeV (Delta -0.05 to +0.36) | requires alpha_s 0.075 (SM) vs 0.1180 measured |
| m_p | alpha_s and quark masses (lattice QCD) | closes at the percent level (literature, not recomputed) | |

## Sensitivities (iteration 123)

Exponents d ln O / d ln x at the real values, others fixed (inputs defined at M_Z; see [iteration 123](iterations/iter-123-report.md) for limits). Hydrogen binding energy: alpha 2, y_e 1, v/M_Pl 1. Proton mass: alpha_s 5.4, v/M_Pl 1.0, any quark Yukawa at most 0.07. Neutron minus proton: y_d +3.1, y_u -1.4, alpha -0.9, alpha_s -3.9. Neutron decay rate (with phase space): alpha_s -21.8, y_d +18.6, y_u -8.8, y_e -1.1. Hydrogen stays stable until alpha x 2.01 (m_p fixed) or x 1.65 (m_p following M_Z; model margin 29% too large); until the quark mass difference falls to x 0.60.

## Count and non-closures (iteration 106)

28 inputs (27 pure numbers once a unit mass is chosen); 25 if Koide, the Cabibbo relation and supersymmetric unification all held. Non-closures computed here: alpha Rb vs Cs (5.5 sigma), M_W CDF II (4.5 sigma), the muon anomaly in the 2024 evaluation (3.2 sigma), gauge couplings in the SM (77 sigma). Closure without theory: Koide (0.9 sigma). Details: [iteration 106](iterations/iter-106-report.md).

## Graph analysis (iteration 112)

Counts of possible graphs, the number of equivalent seed choices and the shape of this graph against random graphs are in [iteration 112](iterations/iter-112-report.md). Main points: hubs are bookkeeping (3 children against 2.5 for random once only dynamical relations are kept); 18 of 28 inputs feed none of the dynamical relations; 20 of 28 inputs are flavour. The analytic reading is in [synthesis.md](synthesis.md).
