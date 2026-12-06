# Iteration 18 plan (2026-12-06): the MDL ranking against long laws; its false-alarm rate

Branch `iter-18`. Rules written before the runs.

| Node | Rule | Gate |
|---|---|---|
| 18E1 long-law control | plant 12 shapes with exactly 5 leaves, same noise levels and repeats as iteration 17; report strict recall and "shorter shape picked" for max-error and MDL | report; a loss of MDL against max error at any noise is stated plainly |
| 18E2 MDL false alarms | `fit.search(mode="mdl", null="matched", n_null=100)` on 40 random monotone 6-point datasets; false alarm = p < 0.01 | <= 5% |
