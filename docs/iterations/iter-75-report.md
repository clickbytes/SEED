# Iteration 75 report (2026-12-06)

Plan: [`iter-75.md`](iter-75.md). Output: `experiments/2026-12-06-iter75/output-iter75.txt`. Probe 116. Pool: 120 Feynman and bonus formulas plus 166 own equations.

Links from limits of constants: 6 (5 cross-corpus). Control (random non-constant variables, matched counts, 10 repetitions): [6, 8, 11, 7, 10, 8, 6, 14, 11, 9], mean 9.0, max 14. Gate (real above the control maximum): **not met**; the real count is below the control mean.

## The six links, by physical judgement (mine)

| link | judgement |
|---|---|
| II.21.32 (c to infinity) matches II.4.23 | true (retarded potential to Coulomb; already found in iteration 61) |
| rel.kinetic_energy (c to infinity) matches I.14.4 | coincidence of shape: it gives `m v^2 / 2`, the pattern `S*S^2/2` of the spring energy `k x^2 / 2`; the physical Newtonian kinetic energy is in the own corpus, not in the Feynman pool, and the match is a different formula of the same pattern |
| II.36.38, B.Jackson2.11, B.Weinberg15.2.1 (4 links) | coincidences of coarse pattern (gyroradius, Newton force, critical density share a bare product-quotient shape) |

One true link in six, and the pattern match is coarse enough that the random control finds more links than the constants do.

## Reading

- Dropping variable names (to cross the naming gap between corpora) costs the specificity that made iteration 61 work: with exact names the null was 0, with name-erased patterns the control finds 9 on average. The exact-name finder (F006) stays the instrument; a name-invariant version would need the dimension of each variable in the key (dimension-typed pattern), not just the tree.
- Registered negative; the two true Newton limits of the own corpus remain the only physically meaningful cross-set relations, recoverable only when the names agree.

## Next

```mermaid
graph TD
  I75([iter 75: name-erased pattern match not above control]) --> I76[76 dimension-typed pattern: key = tree plus the dimension of each leaf; same control]
  I76 --> I77[77 symmetry-compression measure]
```
