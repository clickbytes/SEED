# Iteration 24 plan (2026-12-06): a shuffled-domain null for the analogy result

Branch `iter-24`. Rules written before the run. A control that was missing from the first pass: how many "cross-domain" classes appear when domain labels carry no information?

| Node | Rule | Gate |
|---|---|---|
| 24M1 | permute the domain labels over the 166 equations 500 times; count classes (power-law, skeleton, inner-sum) with members from >= 2 domains; compare with the real count (25 at 166 equations) | report the null mean and 95th percentile; prediction: the real count is above the 95th percentile (labels carry some information) but not by a large factor (class structure, not domain, drives most of the count) |
