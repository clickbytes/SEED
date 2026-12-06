# Iteration 52 report (2026-12-06)

Plan: [`iter-52.md`](iter-52.md). Output: `experiments/2026-12-06-iter52/output-iter52.txt`. Probe 098. The second corpus is the repository's own 166 equations (right-hand sides): **not independent**; this is a replication of the measurement, not of the independence.

| set | formulas | tokens | entries | bits saved | null mean, 95% interval | above 97.5th |
|---|---:|---:|---:|---:|---|---|
| Feynman 100 (iteration 48, for comparison) | 100 | 1,257 | 11 | 826 (9.3%) | 4 [1, 18] | yes |
| own corpus, all | 166 | 1,326 | 4 | 399 (4.1%) | 19 [0, 114] | yes |
| own corpus, train half | 113 | 930 | 3 | 364 (5.6%) | 13 [0, 86] | yes |
| own corpus, held-out half | 53 | 396 | 0 | 0 | 0 [0, 0] | **no** |

Registered gate (above the null's 97.5th percentile in the whole corpus **and** in the held-out half alone): **not met**: the held-out half has too few and too short formulas (7.5 tokens each against 12.6 in the Feynman set) for any dictionary entry to pay for itself.

Entries found in the own corpus: `1 - v**2/c**2` (6 uses), `1 - 2GM/(c**2 r)` (2), `Lambda c**2/3` (2), `v/c` (2). Transfer check (descriptive, no null possible because the patterns match up to renaming): the Lorentz factor occurs in 7 own-corpus formulas, `1 - X**2/c**2` in 10, the Doppler factor in 1, the Planck/Bose factor in 0 (the corpus has no occupation-number law).

## Reading

- The sharing replicates **in direction and in principle** (the Lorentz factor again heads the dictionary) but is weaker (4.1% against 9.3%) and rests on essentially one piece of physics (special and weak-field relativity). The own corpus is made of short, curated laws; short formulas leave little to share, which is the same bias that produced the 61% unit-fixed share of F001.
- The held-out half cannot confirm anything: 53 short formulas are below the size at which this measure has power. Not a negative result for the claim, a limit of the instrument; recorded so that F005 is not cited as "replicated on held-out data".
- F005 therefore stays at its Feynman-set evidence; the second independent corpus is still missing, and the 20 bonus equations of the same authors (Goldstein, Jackson, Weinberg, Schwartz sources) are the natural next candidate, as a table to be parsed.

## Next

```mermaid
graph TD
  I52([iter 52: sharing replicates in direction, held-out half has no power]) --> I53[53 parse the 20 bonus equations; with the 100, a 120-formula corpus from the same authors]
  I53 --> I54[54 layer 2: invariances as operators on the formulas]
```
