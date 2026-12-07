# Iteration 134 plan (2026-12-07): is the near-criticality of the Higgs special?

Committed before the recorded run. Instrument validated before this plan (below), which is allowed: the gate is a check of the instrument against published numbers, not against the statistic.

## Question

The owner asked what a "seed" equation could look like; the candidate with a record of predicting a number is the condition that the Higgs potential is flat at the Planck scale, lambda(M_Pl) = 0 and beta_lambda(M_Pl) = 0 (Froggatt and Nielsen 1995: M_t = 173 +- 5, M_h = 135 +- 9 GeV; Shaposhnikov and Wetterich 2009: M_h = 126 GeV; both read at abstract or search level). Buttazzo et al. (arXiv 1307.3536, read: section 4, table 3, eqs. 59-61, appendix B) find lambda(M_Pl) = -0.0143 and beta_lambda vanishing at 1e17-1e18 GeV, and call the vanishing of beta "an accidental cancellation". Nobody, in what was read, asks how often a parameter point would be this close to criticality by chance. That is the question here.

## Instrument (validated)

`experiments/2026-12-07-iter134/rge134.py`: running of g1, g2, g3, y_t, lambda in MS-bar with the three-loop beta functions of appendix B of Buttazzo et al. (transcribed from the LaTeX alt-text of the ar5iv HTML; y_b and y_tau dropped), RK4 in ln mu^2. Started from the paper's own values at mu = M_t = 173.34 GeV (lambda 0.12604, y_t 0.93690 from their eq. 59, g2 0.64779, gY 0.35830, g3 1.1666), it gives at M_Pl = 1.22e19 GeV: g1 0.6154, g2 0.5055, g3 0.4873, y_t 0.3825, lambda -0.0144, against the paper's 0.6154, 0.5055, 0.4873, 0.3825, -0.0143; lambda crosses zero at 6.5e9 GeV (paper: about 1e10) and beta_lambda vanishes at 2.9e17 GeV (paper: 1e17-1e18). Gate RC-G0 (to be re-run in the recorded output): all five within 0.001.

## Observed point

PDG values: M_t = 172.57 +- 0.29 GeV (pdgLive average), M_h = 125.20 +- 0.11 GeV (PDG 2024 listing), alpha_s(M_Z) = 0.1180 +- 0.0009 (data/pdg-2024/values.md). Couplings at mu = 173.34 GeV from the paper's linear formulas (eq. 59) with these inputs. Outputs: lambda_obs(M_Pl), beta_obs(M_Pl) (beta = d lambda / d ln mu).

## Null (two priors, both registered)

The gauge couplings are kept at their observed values; M_t and M_h are drawn, 20,000 points each:

- P1: uniform in [50, 300] GeV for both;
- P2: log-uniform in [10, 1000] GeV for both.

Matching (approximate, exact at the observed point by construction): y_t(173.34) = 0.93690 M_t / 173.34 GeV, lambda(173.34) = 0.12604 (M_h / 125.15 GeV)^2. Points where a coupling exceeds 4 pi or becomes undefined below M_Pl count as not critical. Seed of the generator: 2026134.

Statistic: the fraction of draws with |lambda(M_Pl)| <= |lambda_obs(M_Pl)| and |beta(M_Pl)| <= |beta_obs(M_Pl)|; p = (1 + count) / (N + 1); also each condition alone (described, not gated).

## Gates and reading fixed in advance

- RC-G1 (P1) and RC-G2 (P2): p < 0.01.
- **Both met**: near-criticality is unusual under both priors; it enters `leads.md` as a lead with -log2(p) as the number of bits it would explain (no finding without an outside step, rule 16).
- **Neither met and both p > 0.05**: near-criticality is not unusual for parameter points of this kind; the "seed" reading of section 3 of the owner's discussion is recorded as not supported, in `negatives.md`.
- **Otherwise**: the answer depends on the prior; recorded as inconclusive, with both numbers.
- Described, not gated: the M_t that makes lambda(M_Pl) = 0 with the observed M_h and alpha_s (Buttazzo's linear formula gives 171.0 GeV); the point (M_t, M_h) where both conditions hold at once; distances from the observed point in standard deviations.

## Limits known before the run

The priors are a choice; the ranges are a choice; gauge couplings are held fixed; the matching away from the observed point is tree-level scaled; one analyst. A metastability requirement (lifetime of the vacuum) is not imposed.
