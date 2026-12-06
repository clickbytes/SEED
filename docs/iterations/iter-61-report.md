# Iteration 61 report (2026-12-06)

Plan: [`iter-61.md`](iter-61.md). Output: `experiments/2026-12-06-iter61/output-iter61.txt`. Probe 106. Corpus: the 120 Feynman and bonus formulas; nothing planted.

| | links (exact, variable names included) |
|---|---|
| real | 4 |
| null: 15 relabellings | 0 in every repetition |

Gate (real above the null maximum): **met**.

## The links

| link | physics |
|---|---|
| I.6.2b with theta1 -> 0 gives I.6.2 | a Gaussian centred at theta1 reduces to the centred Gaussian: a parameter set to zero |
| II.21.32 with c -> oo gives II.4.23, and the same with v -> 0 | the potential of a moving charge (retarded potential) reduces to the Coulomb potential: the static limit (two routes, one relation) |
| II.24.17 with d -> oo gives I.29.4 | the waveguide wavenumber `sqrt(omega^2/c^2 - pi^2/d^2)` reduces to the free-space `omega/c` when the guide width goes to infinity |

Three distinct relations, each a true parent-child pair between laws of the set.

## Reading

- On data in which nothing was planted, exact limit relations between laws exist and are far from chance: 4 links against 0 in 15 relabelled copies. The test of iteration 58 had no power because it matched shapes; exact matching has it (iteration 60 showed recall 95% on planted pairs, and here the null is empty).
- They are **sparse**: 3 relations among 120 formulas. The Feynman set contains one form of each law, so the parent-child pairs that exist are accidents of how the lectures were written (the Coulomb potential and the retarded potential are both in the set). The Newtonian limits of relativistic momentum and energy do not appear because the set has no `m v` with the same variable names as `m_0 v`; this is a limit of the naming, not of the physics.
- The relation to the layers of `definitions.md`: layer 3 (parent laws) would reduce the description of a child to "the parent at a limit", a saving of the whole child formula; here at most 3 formulas of 120 (2.5%) can be saved that way. Parent-child structure is real but is not where the bits of this corpus are.

## Next

```mermaid
graph TD
  I61([iter 61: 3 real parent-child relations, none in the null]) --> I62[62 consolidation: F006 limit relations, findings README, summary, owner graph]
  I62 --> I63[63 regime parameters: the dimensionless arguments of the formulas and the natural scales (c, hbar, kT, GM) they are measured against]
```
