# Iteration 56 report (2026-12-06)

Plan: [`iter-56.md`](iter-56.md). Output: `experiments/2026-12-06-iter56/output-iter56.txt`. Probe 102. Corpus: the 100 Feynman formulas and the 20 bonus formulas (120).

Bits explained by units for a formula = -log2 (share of random variable redraws that keep it dimensionally homogeneous), 4,000 draws each.

| quantity | value |
|---|---|
| formulas with at least 2 bits explained | 68% (**registered prediction: 90%; violated**) |
| formulas with no hit in 4,000 draws (at least 12 bits) | 4 (3%) |
| median, quartiles (bits per formula) | 4.0; 0.0 and 6.8 |
| total (lower bound) | at least 504 bits |
| raw cost of choosing the distinct variables | 3,197 bits (pool of 115 name-dimension pairs) |
| share explained by units | at least 15.8% |

By number of distinct variables (median bits): 2 variables 0.0 (15 formulas), 3: 2.5, 4: 4.0, 5: 6.2, 6: 10.6.

## Reading

- **Units explain little for products.** A formula that is a product of powers of its variables is homogeneous for every assignment, so units cost it nothing to specify; the 15 two-variable formulas have a median of 0 bits. Units constrain through sums (all summands must share a dimension) and through arguments of functions (exponentials, trigonometric functions, logarithms must receive dimensionless quantities); the bits grow with the number of variables because such constraints multiply (10.6 bits at six variables).
- Units account for at least 16% of the raw cost of choosing the variables of a formula and 504 bits in total; the typed dictionary of the same corpus saves 874 bits (iteration 51, on the 100 formulas, a different currency). So in this corpus the two layers are comparable in size, with the dictionary somewhat larger, and neither comes near explaining the formulas: even together they leave most of the description.
- The independent-corpus result of iteration 46 (26% unit-fixed, below the null) and this one agree: for formulas that contain sums and functions, units constrain the choice of variables considerably, but this is a constraint on the choice, not on the form of the law, and it is moderate.
- Limit: homogeneity is tested for the right-hand side only, with the output unconstrained; the check counts any dimensionally consistent redraw as equal, and redraws are made within the corpus pool, so the number depends on the pool (115 pairs).

## Next

```mermaid
graph TD
  I56([iter 56: units pay at least 504 bits, 16% of the variable-choice cost]) --> I57[57 definitions note: layers, currencies and numbers on one page]
  I57 --> I58[58 symmetry layer: exchange symmetry of the formulas, with the same redraw method]
```
