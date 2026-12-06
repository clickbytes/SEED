# Iteration 17 plan (2026-12-06): does description length improve recall of planted laws?

Branch `iter-17`. Rules written before the run. Smoke check: both rankings agree on exact data (done in iter 15).

| Node | Rule | Gate |
|---|---|---|
| 17D5 | same 12 planted shapes, 6 points, noise {1e-3, 1e-2, 3e-2} as P3, 10 repeats each; compare (a) winner by smallest max error, (b) winner by MDL (P log2 rms + 4 (2L - 1)); a hit = winner has the same shape as the planted one; also hit-or-tie = true shape within 1.5 x of the best score | MDL strict recall >= max-error strict recall at every noise, and false picks of a *longer* shape than planted reduced |
