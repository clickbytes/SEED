# Iteration 44 report (2026-12-06): critical review; F001 narrowed by a vocabulary null

Owner's question: what is missing or skipped, as mathematics and physics; is the work too multi-directional? Full answer: [`../critical-review.md`](../critical-review.md). Output: `experiments/2026-12-06-iter44/output-iter44.txt`. Probes 089-090.

No gate was registered: the two checks were run as part of the review, so this is explore mode.

| check | physics | other sciences |
|---|---|---|
| real laws, share with exactly one dimensionless group | 61.4% | 19.4% |
| random symbol sets of the same sizes from the field's own vocabulary, share among those with at least one group | 60.2% | 40.4% |
| random sets with no group at all (no law possible) | 25.2% | 13.4% |
| laws containing a dimensional constant | 88 of 166 | 0 of 31 |
| share fixed after setting constants to 1 | 61.4% | 19.4% |
| share fixed among laws without a dimensional constant | 68% (53 of 78) | 19% |

## Reading

- **F001 is narrowed.** The unit-fixed share of physics laws equals what random sets of physical quantities give. The finding is about the vocabulary of quantities, not about laws. The physics-vs-other gap stands as a difference between vocabularies, and outside physics real laws are less fixed than their vocabulary would give (6 of 31 against about 12.5 expected).
- The constants confound is ruled out.
- The null uses each corpus's own symbols, which were introduced because laws needed them; an independent vocabulary (for example the SI brochure's list of derived quantities) would be a cleaner null.
- This is the third time a headline number fell to a null added late (meter near-integer criterion, cross-domain count, now the fixed share). The review's first recommendation is to write the null before the count.

## Next

```mermaid
graph TD
  I44([iter 44: review, F001 narrowed]) --> A[45 definitions: description length per law; write the nulls first]
  A --> B[46 independent corpus: AI Feynman equation list, frozen, with units]
  B --> C[47 layer 1 units against vocabulary null on that corpus]
  C --> D[48 layer 2 symmetry: what rotation, parity, exchange and scaling fix beyond units]
  D --> E[49 layer 3 parent equations: derivation graph, count independent laws]
  E --> F{bits left unexplained}
  F -- none --> G[write up: known principles pay for the corpus]
  F -- some --> H[that remainder is the subject]
```
