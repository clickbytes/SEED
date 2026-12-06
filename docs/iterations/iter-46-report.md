# Iteration 46 report (2026-12-06)

Plan: [`iter-46.md`](iter-46.md) (null and prediction written before the count). Output: `experiments/2026-12-06-iter46/output-iter46.txt`. Probe 092. Corpus: the 100 Feynman equations.

| reading | real unit-fixed share | vocabulary null (mean, 95% interval) | real minus null |
|---|---:|---|---:|
| (a) constants as variables | 26.0% | 40.2%, [31.4%, 50.0%] | -14.2 points |
| (b) constants set to 1 | 26.0% | 42.6%, [31.4%, 50.0%] | -14.2 points |
| (c) without the 6 free-quantity equations, (a) | 27.7% | 41.4%, [29.6%, 48.8%] | -11.5 points |
| (c) without them, (b) | 27.7% | 40.0%, [30.8%, 48.2%] | -11.6 points |

By number of quantities n (variables plus output), reading (a): real fixed/total against the null share among sets with a group:

| n | real | null |
|---:|---:|---:|
| 3 | 9/15 = 60% | 75% |
| 4 | 11/36 = 31% | 59% |
| 5 | 6/27 = 22% | 34% |
| 6 | 0/13 | 8% |

Mean quantities per law: Feynman 4.65, the repository's own corpus 3.75.

## Result against the registered prediction

- Prediction "real within 5 points of the null in every reading": **violated**, and in the opposite direction from the own-corpus result: the real laws are *less* unit-fixed than random sets from their vocabulary, in every stratum with data (real below the null at n = 3, 4, 5, 6) and below the null's 2.5th percentile in readings (a), (b) and the (c) variants.
- Gate "above the 97.5th percentile": **not met** (it is below the 2.5th).
- The constants confound is again absent (real share identical in (a) and (b)).

## What this does to F001

- **The 61% was substantially a property of the repository's corpus.** On an independent list of 100 laws the unit-fixed share is 26%, not 61%. Part of the gap is law length (own corpus 3.75 quantities per law against 4.65, and the share falls steeply with n) and part is that, at equal n, the own corpus is also higher (n = 4: 60% against 31%). The own corpus was written by the analyst, who favoured short, clean laws; this is the selection effect named in the review, now measured.
- **A new, opposite statement holds on this corpus:** textbook laws are *less* unit-fixed than arbitrary combinations of physical quantities of the same size. A law is a constraint beyond dimensional consistency: dimensionless functions of several groups (exponentials of ratios, trigonometric forms, sums of terms) are the rule, not the exception, once the corpus is not curated for monomials.
- F001's headline ("units fix most physics laws") is withdrawn; what survives is "the share is a function of law length and of the vocabulary, and real laws sit below the vocabulary null".
- Limits: the dimensions are assigned by me (homogeneity check passes 100/100, see iteration 45); the Feynman set is a different slice of physics (more electromagnetism and quantum, no cosmology); its equations were chosen for symbolic-regression difficulty by the authors, which is also a selection, though not mine.

## Next

```mermaid
graph TD
  I46([iter 46: F001 withdrawn as stated]) --> I47[47 definitions note: structure as description length; what layer 1 pays for the 100 equations in bits]
  I47 --> I48[48 layer 2: symmetry and invariance, first operator-level step]
```
