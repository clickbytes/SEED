# Iteration 345 · equal-budget inverse continuation

Status: complete

At all eight prespecified off-grid phase points, a shape-preserving cubic seed reaches the 10⁻⁹ meV mass residual threshold after one Newton update. Piecewise linear seeds reach it after one update once and within two updates all eight times. Nearest archived seeds reach it after two updates three times; five miss the threshold in budget. All seeds receive the same two update opportunities, and one update requires five forward vector evaluations plus one readout.

The eight refined cubic points also pass the original full 102 and 120 gates, with best common gates from 0.99061 to 0.99489. This comparison ranks computational predictors within an already identified branch. It does not evaluate whether any interpolation predicts new physical data.

Reproduce with `python experiments/2026-12-11-iter345/equal_budget.py`. [Full output](../../experiments/2026-12-11-iter345/output-budget.txt).
