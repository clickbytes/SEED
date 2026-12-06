# Iteration 43 report (2026-12-06): which result is strongest? A findings folder

Question from the owner: which lead is the strongest, and can anything go into a `findings/` folder?

Analysis run: `experiments/2026-12-06-iter43/iter43.py` (probe 088), robustness of the physics-vs-other determinacy contrast, the best-supported positive result:

- frozen split: train 64%, held-out 57% (never used for tuning);
- laws only (definitions and identities removed): 60% against 22%;
- one-sided hypergeometric p = 1.4e-05;
- higher in physics in every stratum of the number of quantities;
- mechanism: equal mean number of quantities (3.75 vs 3.81), lower dimension rank outside physics (1.61 vs 2.26).

Created `findings/` with an admission rule (scope, a survived control, caveats including novelty) and four findings (F001 units fix most physics laws; F002 the left-over numbers are geometry; F003 no short formula for CODATA ratios; F004 forms are domain-specific), plus a ranked list of leads.

Ranking and reasons are in `findings/README.md`. The strongest lead is F001 + F002 ("a physics law is mostly units plus geometry"), and the single most useful next experiment is to repeat both counts on an equation list assembled independently of this repository, because the author of the corpus is also its analyst.

```mermaid
graph TD
  I43([iter 43: findings/ created]) --> A[44 freeze an independent equation list: source chosen before looking, extraction rules written first]
  A --> B[45 recount F001 and F002 on it: gate = gap at least a factor 2, share of 1, small fractions and geometric pi at least 80%]
  B -- holds --> C[promote F001+F002 to confirmed; write a short note]
  B -- fails --> D[withdraw or narrow F001/F002; record in negatives]
  I43 --> E[H2 residual engine pilot, high risk]
  I43 --> F[owner decisions 1-3]
```
