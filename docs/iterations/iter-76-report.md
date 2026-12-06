# Iteration 76 report (2026-12-06)

Plan: [`iter-76.md`](iter-76.md). Output: `experiments/2026-12-06-iter76/output-iter76.txt`. Probe 117. A first run failed on a `pattern()` signature mismatch because a text replacement missed CRLF line endings; fixed and rerun, no change to the design.

Links from limits of constants: **2**; control (random non-constant variables, matched counts): [1, 5, 2, 3, 2, 2, 4, 1, 3, 3], mean 2.6, max 5. Gate (real above the control maximum): **not met**.

| link | judgement (mine) |
|---|---|
| II.21.32, c to infinity, matches II.4.23 | true: retarded potential to Coulomb |
| rel.kinetic_energy, c to infinity, matches mech.kinetic_energy | true: relativistic to Newtonian kinetic energy (within the own corpus; this is the pair iteration 75 matched to the spring energy by coincidence) |

## Reading

- Typing leaves by dimension removes all coincidences of iteration 75: both remaining links are real, and none crosses the two corpora. With the dimension in the key, the 4 coincidental links of iteration 75 disappear.
- The control still averages 2.6 links (max 5), so the count is not above chance by the registered gate, though the control's links are not checked for physical truth and the real ones are 2 of 2 true. Precision rather than count is the better statistic here; a precision comparison needs the control links judged, which requires my reading of up to 26 links and would be a judgement not a measurement.
- Cross-corpus links: none. The Feynman set contains no formula with the dimension pattern of the Newtonian limits of the own corpus, so the pools overlap only through the same textbook laws written differently.

## Next

```mermaid
graph TD
  I76([iter 76: dimension typing removes coincidences; count not above control]) --> I77[77 judge the control links against the real ones: precision by a registered rule (same-theory pair listed in the family corpus)]
  I77 --> I78[78 symmetry-compression measure]
```
