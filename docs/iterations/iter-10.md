# Iteration 10 plan (2026-12-06): meter v2 and relations between constants

Branch `iter-10`. Rules written before the run.

| Node | Rule | Gate |
|---|---|---|
| 10W1 meter v2 | `calibrate(match_integer=True)`: a target within 5% of an integer gets nulls at the same relative offset from nearby integers. Rerun probe 050 with it, and require a formula to match within 3 sigma to count as a candidate | report corrected p per target; prediction: the two near-integer hits (deuteron-proton 1.999, triton moment 2.979) lose significance (corrected p > 0.05) |
| 10W3 relations | independent precise numbers: 1/alpha, m_p/m_e, m_mu/m_e, mu_p/mu_N, mu_n/mu_N, m_n/m_p; targets = all pairwise products and quotients plus squares, folded into [1.2, 5000] (v or 1/v), duplicates removed; meter v2 with 3 sigma rule | prediction: none within 3 sigma; any hit goes to confirm mode |
