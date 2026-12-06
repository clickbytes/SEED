# Iteration 51 report (2026-12-06)

Plan: [`iter-51.md`](iter-51.md). Output: `experiments/2026-12-06-iter51/output-iter51.txt`. Probe 097.

| dictionary | bits saved (real) | null mean, 95% interval | real minus null mean |
|---|---:|---|---:|
| by variable name (iteration 48) | 826 | 4 [1, 18] | +822 |
| by dimension type (this iteration) | 874 (10.5%) | 70 [-15, 209] | +804 |

Both registered gates are met as written: typed saving above the typed null's 97.5th percentile (874 against 209) and above the name-based 826 bits (874).

## Reading

- **Gate 2 is met literally and carries no meaning.** The typed null is itself larger (70 bits against 4), because typing replaces 93 names by 45 dimension words and so creates sharing in random formulas too. Net of its null the typed dictionary gains nothing over the name-based one (+804 against +822 bits). The registered comparison should have been made net of the null; recorded as a design error of this plan.
- What the typing does do: it merges pieces that differ only in the name of a quantity of one dimension. The Lorentz factor now appears 8 times (6 with `v` and 2 with `u`), the Boltzmann argument 3 times (2 before), and the Planck factor is found with `omega` as frequency. Seen from the physics, the dictionary has the same 7 pieces as before, written in a name-independent form. One entry (`1/(1_1 - 1)`) is an artefact of dimensionless variables being typed as "1"; it should be disregarded.
- Conclusion for the line of work: **units add no sharing beyond what names give**; in this corpus, the repeated pieces are determined by which quantities are combined, and the typed view is a cleaner description of the same pieces, not additional structure. This is a negative for the hope that dimensional typing would expose further sharing.

## Next

```mermaid
graph TD
  I51([iter 51: typing adds nothing net of its null]) --> I52[52 second independent corpus: a different source, same pipeline, same gates, net-of-null comparison registered]
  I52 --> I53[53 layer 2: invariances (scaling, rotation, exchange) as operators on the formulas]
```
