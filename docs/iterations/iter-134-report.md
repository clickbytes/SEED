# Iteration 134 report (2026-12-07): is the near-criticality of the Higgs special?

Plan: [`iter-134.md`](iter-134.md), committed before the recorded run (commit 0343677). Scripts and output: `experiments/2026-12-07-iter134/rge134.py` (three-loop running), `crit134.py`, `output-crit134.txt`. Probe 174. Lead 41. Asked by the owner ("what would a seed equation look like, with a stabilising parameter as Einstein did"); this is the test of the answer given in the conversation.

## Instrument (RC-G0, met)

Started from the couplings of Buttazzo et al. (arXiv 1307.3536) at mu = 173.34 GeV, the three-loop running gives at M_Pl = 1.22e19 GeV: g1 0.6154, g2 0.5055, g3 0.4873, y_t 0.3825, lambda -0.0144; the paper gives 0.6154, 0.5055, 0.4873, 0.3825, -0.0143. lambda crosses zero at 6.5e9 GeV (paper: about 1e10), beta_lambda vanishes at 2.9e17 GeV (paper: 1e17 to 1e18).

## Observed point

With M_t = 172.57 GeV, M_h = 125.20 GeV, alpha_s = 0.1180: **lambda(M_Pl) = -0.0106, beta_lambda(M_Pl) = +0.00017** (d lambda / d ln mu).

## Gates

| prior for (M_t, M_h), 20,000 draws | blow up before M_Pl | abs(lambda) at most observed | abs(beta) at most observed | both | p | bits | gate |
|---|---|---|---|---|---|---|---|
| P1 uniform in [50, 300] GeV | 12,228 | 241 | 136 | 23 | **0.0012** | 9.7 | RC-G1 **met** |
| P2 log-uniform in [10, 1000] GeV | 11,424 | 254 | 21 | 4 | **0.00025** | 12.0 | RC-G2 **met** |

Reading fixed in the plan: both met, so **near-criticality is unusual under both priors** and enters [`../leads.md`](../leads.md) as lead 41, worth 10 to 12 bits if it were a law (out of the 263 bits of the information budget). It is not a finding (rule 16).

Post hoc, not gated: counting only the draws whose couplings stay finite up to M_Pl (a theory that exists up to the Planck scale), p = 0.0031 (P1) and 0.00058 (P2); the conclusion does not change. Against a Bonferroni correction over the whole log (0.05/174 = 0.00029) P2 passes and P1 does not.

## Described (not gated)

- **lambda(M_Pl) = 0 needs M_t = 170.81 GeV** at the observed M_h and alpha_s (Buttazzo's linear formula: 171.0). The PDG average 172.57 +- 0.29 GeV is 6.1 experimental standard deviations away; the top mass measured at hadron colliders is not the pole mass to better than about 0.5 GeV (paper: 0.3 GeV non-perturbative; a 2024 proceedings cited in the review of iteration 128 puts the combined mass at -4.3 sigma from stability before a 0.5 GeV scheme uncertainty).
- **Both conditions at once** (lambda = 0 and beta = 0 at M_Pl): M_t = 174.26, M_h = 132.0 GeV. Froggatt and Nielsen (1995) predicted 173 +- 5 and 135 +- 9 from the same two conditions; the observed Higgs is 6.8 GeV lighter than the doubly critical point.

## What this says

The observed (M_t, M_h) lies on a thin strip of the plane where the Higgs potential is almost flat at the Planck scale; a random point lands there about once in a thousand to once in four thousand draws. That makes the condition "lambda and its beta function vanish at M_Pl" a candidate for the stabilising condition the owner asked about: it would fix M_h given M_t (one input fewer) and would predict the top pole mass near 171 GeV. It does not touch the other 26 inputs. It is not exact: the observed point misses the doubly critical point by 7 GeV in M_h.

## Limits

- **Not blind**: the near-criticality of the observed point was known from the literature before the test was designed. The test measures how unusual it is, not whether it was predicted.
- The priors and their ranges are choices; two were registered and both pass, but no prior is privileged by physics.
- Only M_t and M_h are drawn; gauge couplings and alpha_s are held at their observed values.
- Matching away from the observed point is tree-level scaled (y_t proportional to M_t, lambda to M_h^2); y_b and y_tau are dropped; one analyst, one implementation.
- The first recorded attempt used the paper's linear matching for every draw, against the plan; it was corrected before any output was produced. The corrected script was started (05:34) with a descriptive scan written as about 5,000 sequential runs; I then misread the process list, wrongly concluded that this process had ended without output, and started a vectorised version (06:00), whose output is the recorded one. The first process was in fact still running; it was found holding the output file after the merge and stopped before it finished (erratum, same day). The vectorisation does not change any number in the plan.
