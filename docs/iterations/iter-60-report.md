# Iteration 60 report (2026-12-06)

Plan: [`iter-60.md`](iter-60.md). Corpus: `src/seed/corpus/families.py` (21 parent -> limit -> child entries after two corrections below). Output: `experiments/2026-12-06-iter60/output-iter60.txt`. Probe 105.

| measure | result | registered target |
|---|---|---|
| recall: the true limit is found as a formula of the pool (family, own corpus, Feynman and bonus formulas) | 20 of 21 = 95% | at least 70%: **met** |
| the only miss | van der Waals with b -> 0: sympy returns an expression equal to the child but written differently (`R*T/V - a/V**2` against its own form); found by simplification, not by exact match | |
| precision: true links / all links found for the family parents | 20 of 37 = 54% | at least 70%: **not met as defined** |

## The 17 "other" links

Every parent also reaches other formulas by other limits. Of the 17 extra links, 16 lead to the child of the same family or of a sibling by another valid limit (time dilation to `t` by v -> 0 as well as by c -> infinity; Schwarzschild dilation to `t` by G -> 0, M -> 0 or r -> infinity; the Friedmann equation to its flat form by a -> infinity or c -> 0 as well as k -> 0), and 1 leads to the rest energy `m c^2` of the own corpus by p -> 0, also a true physical limit. By physical judgement (mine) 36 of the 37 links are valid and none is spurious; by the registered definition, which counts only the pair written in the ground truth, precision is 54% and the target is **not met**. The definition was too strict for a finder that finds every limit, and is recorded as a design error, not adjusted.

## Corrections made while running (recorded, not hidden)

1. Two entries were wrong in the first draft of the family corpus and were removed or repaired before the numbers above: the Compton entry used the symbol `E`, which sympy reads as Euler's number (renamed `Ek`), and the Bose-occupation entry (`1/(exp(h nu/kT) - 1)` to `kT/(h nu)`) is an asymptotic form, not a limit (the limit diverges) and was removed. The first draft's recall was 20/22 = 91%.
2. The recall printed in the first run was computed from the limit itself, not from the lookup in the pool; the lookup version was added and gives the same 20 of 21.

## Reading

- On a corpus that contains families the limit finder works: 95% of the ground-truth pairs are recovered with the correct variable and direction, including the Newton limits of special relativity (momentum, kinetic energy, velocity addition, time dilation, length contraction, Doppler), the Coulomb limit of the retarded potential, Planck to Rayleigh-Jeans, the oscillator to equipartition, Compton to Thomson, Kepler for a test mass, damped to undamped, and van der Waals to the ideal gas in two steps.
- This proves the instrument, **not that nature is organised in families discoverable from unlabelled formulas**: the corpus was written by me with the answer in view, and the finder was told to look for exactly these relations. What it adds to the earlier iterations is power: iterations 58 and 59 could not tell "no structure" from "no power", and now the finder is known to recover 95% of planted limit relations.
- Next, the finder can be run in the direction the project actually needs: on a mixed corpus where parents and children are *not* labelled, to see how many family links it finds that were not planted. The own corpus (iteration 59) gave 2 links of that kind (kinetic energy, momentum), consistent with the planted rate.

## Next

```mermaid
graph TD
  I60([iter 60: finder recalls 95% of planted limits]) --> I61[61 the finder on unlabelled data: mix the 21 families into the 120 Feynman and 166 own formulas; how many links beyond the planted ones, with a null]
  I61 --> I62[62 consolidation: findings F006 (limit finder) and the layer-3 status]
```
