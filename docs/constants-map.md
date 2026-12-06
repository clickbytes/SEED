# Map of dependencies among constants (iterations 103-106)

What follows from what, and whether the relation closes against measurement. Labels: **convention** (fixed by the SI definition, 2019), **by construction** (imposed by the CODATA adjustment; no test), **closes** (independent measurements agree, < 2 sigma), **tension** (2-5 sigma), **does not close** (>= 5 sigma), **proposed** (holds numerically, no theory). Numbers: [iteration 103](iterations/iter-103-report.md).

```mermaid
flowchart TD
    SI[Exact by SI: c, h, e, k_B] --> AT
    A[alpha ~ 1/137] --> AT[Rydberg, Bohr radius, Hartree, r_e, epsilon_0, mu_0<br/>by construction]
    ME[m_e] --> AT
    A -.->|Rb vs Cs recoil: 5.5 sigma<br/>does not close| A
    A --> GE[electron g-factor<br/>QED: tension 2.2 to 3.9 sigma with recoil values]
    A --> RUN[alpha at M_Z<br/>running, iteration 104]
    AS[alpha_s] --> MP[proton mass ~99% from QCD dynamics<br/>lattice QCD, percent level]
    SW[sin2 theta_W] --> MW[M_W from SM fit<br/>closes without CDF II; CDF II 4.5 sigma]
    A --> MW
    ME --> K[m_tau from Koide<br/>closes 0.9 sigma, no theory]
    MM[m_mu] --> K
    A -.->|unification test, iteration 104| AS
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
| m_p | alpha_s and quark masses (lattice QCD) | closes at the percent level (literature, not recomputed) | |
