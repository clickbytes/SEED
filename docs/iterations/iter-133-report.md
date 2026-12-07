# Iteration 133 report (2026-12-07): F005 and F006 on corpora assembled by other people

Plan: [`iter-133.md`](iter-133.md) (commit b7f99ad), amended before the freeze run (commit 4a28eac: T3 null reduced to 300 draws; disclosure of one look at the real T3 count). Scripts and outputs: `experiments/2026-12-07-iter133/` (`prep133.py`, `shape133.py`, `freeze133.py` with `output-freeze133.txt` and `nulls133.npz`, `battery133.py` with `output-battery133.txt`). Data: `data/physics-formulae-patterns/` (CC0, commit 2aa199b of the authors' repository). Probe 173. Item 5 of [`../review-128.md`](../review-128.md), in part.

## The source

Constantin, Bartlett, Desmond and Ferreira (arXiv 2408.11065v2) publish three of their four corpora: 41 expressions from Wikipedia's "List of Scientific Equations Named after People" (the paper says 78) and 70 inflaton potentials from the Encyclopaedia Inflationaris; the Feynman corpus is ours and was not used. 105 of 111 rows parse; the six excluded Inflation rows have unbalanced parentheses in the file and were not repaired. No units are given, so the tests that need dimensions (F007, F008) cannot run on this source.

## Freeze (before the real statistic)

| test | null | power at the first source's effect | decision (rule of iteration 122: gated if power >= 0.80) |
|---|---|---|---|
| T2 shape-level transfer, pooled (2,124 nodes) | 1,000 operator shuffles: mean 66.3, 99th percentile 97 | 0.75 | **not gated** (can neither pass nor fail) |
| T3 exact limit links, pooled (105 formulas) | 300 relabellings: 298 give 0, 2 give 1; maximum 1 | 0.86 | **gated**: more than 1 link |

## Results

| test | result | reading |
|---|---|---|
| T3 (F006) | **2 links**, gate met, p = 0.0033 (none of 300 relabellings reaches 2) | met; **the count had been seen once before the freeze** (disclosed in the amendment); the freeze does not depend on it |
| T2 (F005), not gated | pooled: 256 nodes saved against a null maximum of 110 (p = 0.0010); Wiki 60 against 51; Inflation 196 against 80 | reported with its number; **200 of the 256 nodes (78%) come from one shape, the quotient x/y** (`Mul2(Pow2(S, -1), S)`), the same pattern as in QUDT (292 of 322) |
| secondary (c), reverse transfer, not gated | dictionaries learned on Wiki and on Inflation save 47 and 40 nodes on the 100 Feynman formulas, against shuffled-null 97.5th percentiles of 34 and 26 | both above |

The two links are special cases obtained by sending a parameter to zero: the modified Arrhenius law `A (T/T0)^n exp(-Ea/RT)` becomes the Arrhenius law as n -> 0, and the Bernoulli head with velocity becomes the hydrostatic head as v -> 0. Both are relations an author of a list puts next to each other on purpose.

## What changes

- **F006** was "not replicated" on QUDT (iteration 122). On a corpus selected by other people for another question it **passes a gate powered in advance**, with the two caveats above (count seen before the freeze; links of the "parameter to zero" kind). Its status becomes "replicated weakly on one third-party list (both links a law beside its generalisation), not on QUDT definitions": limit links appear where a list holds families of related laws, and not in a vocabulary of definitions. That is a narrowing as much as a confirmation.
- **F005**: no verdict (power 0.75). The numbers repeat the pattern of QUDT: a large, significant saving that is mostly one generic shape.
- From item 5, the check of the instrument against the authors' published numbers was done afterwards (addendum below); the corpus of the Cambridge Handbook is not public.

## Addendum (post hoc, no gate): the instrument against the authors' numbers

Run after the battery, so it is a check of the parser and not a test: no gate was written before it, and the battery's numbers above do not depend on it. Script and output: `experiments/2026-12-07-iter133/opfreq133.py`, `output-opfreq133.txt`. Operators are counted with the conventions of the paper (nullary x, a, c; unary functions, neg, pow2 to pow4; binary mult, div, add, subtract, pow); variables and physical constants cannot be told apart without the authors' symbol table, so x and c are merged when comparing.

| check | Feynman (100) | Wikipedia (41 released; paper 78) | Inflaton potentials (64 parsed of 70) |
|---|---|---|---|
| per-formula complexity equal to the authors' column | 100 of 100 | 39 of 41 (two differ by 1) | 56 of 64 (eight differ by 1 or 2) |
| frequencies of Table I (operators above 0.01), largest relative difference | 3% | 36% (the release is about half of the paper's corpus) | 13% |
| exponential rank law against Zipf, residual sum of ln f | 1.28 against 6.12 | 0.93 against 5.32 | 1.96 against 12.08 |
| decay rate of f(r) ~ exp(-lambda r): least squares here / authors' Table II | 0.362 / 0.342 +- 0.010 | 0.382 / 0.35 +- 0.03 | 0.315 / 0.266 +- 0.014 |

Reading: the parser counts operators as the authors do (exactly on the Feynman corpus), and the exponential law is reproduced in shape on all three corpora. The decay rates here are 0.02 to 0.05 higher; the method differs (least squares on log frequency against their simulation-based inference), x and c are merged, and two corpora are incomplete, and which of these causes the difference was not checked. One symbol of Table I is garbled in the text extraction and is read as sqrt. This closes the instrument check of review-128 item 5; F007 and F008 on these corpora still need units, which the release does not give.

## Limits

One run; T3 has 300 null draws (resolution 1/301); the power model of the freeze is a Poisson approximation that ignores the null's own saving (for T2 the null already saves 66 nodes), so the power of T2 is uncertain in both directions; the six unparsed rows are all in the Inflation corpus.
