# Iteration 58 report (2026-12-06)

Plan: [`iter-58.md`](iter-58.md). Output: `experiments/2026-12-06-iter58/output-iter58.txt`. Probe 103. Corpus: 120 formulas (100 Feynman and 20 bonus).

| reading | links from limits of constants | same, limits of random variables (10 repetitions) |
|---|---:|---|
| (a) registered: limit shape of at least 5 nodes matches another formula's shape | 1 of 174 limits | [6, 2, 6, 1, 0, 3, 1, 4, 5, 2], mean 3.0 |
| (b) post hoc: shapes of at least 3 nodes | 6 | [5, 8, 7, 7, 4, 4, 6, 2, 7, 3], mean 5.3 |

Gate (real above the maximum of the random repetitions): **not met** in (a) (1 against 6) and in (b) (6 against 8). No limit failed to evaluate.

## The links, read as physics

| link | physics |
|---|---|
| II.21.32 with c -> oo gives II.4.23 | retarded potential of a moving charge, `q/(4 pi eps r (1 - v/c))`, to the Coulomb potential: the static limit. The only link of reading (a); real. |
| I.15.1 with c -> oo gives a product | relativistic momentum to `m v`: the Newtonian limit. Real. |
| II.13.34 with c -> oo gives a product | relativistic current density to `rho v`. Real. |
| III.4.33 with h -> 0 gives a product | Planck energy to the classical equipartition value `k T`: the classical limit. Real, but it matches a 2-node product that anything matches. |
| II.35.21 with kb -> 0, B.Goldstein8.56 with c -> 0 | formal limits with no physical content. |

## Reading

- The mechanical search recovers the two textbook limits that exist among these formulas (Einstein to Newton; Liénard-Wiechert to Coulomb), and a classical limit of a quantum law; but it does **not** do better than limits of arbitrary variables, because most limits of any variable collapse a formula to a product of two quantities and that shape matches half the corpus. The registered test therefore has no power at this corpus size.
- The deeper reason is the corpus: the Feynman Lectures set contains one form of each law (relativistic momentum without the Newtonian one next to it), so a parent and its limit are seldom both present. Limit structure ("the cube of theories") is a property of *families* of laws that this corpus does not hold as families. A corpus organised by theory (each law together with its limits) is the layer-3 data this project still lacks.
- No claim is made from the six links.

## Next

```mermaid
graph TD
  I58([iter 58: limits recover Newton and Coulomb but the test has no power]) --> I59[59 consolidation: summary, findings README, graph for the owner]
  I59 --> I60[60 a theory-organised mini-corpus: mechanics, electromagnetism, thermodynamics each with its limits; then the same test with a power check]
```
