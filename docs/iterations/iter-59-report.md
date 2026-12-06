# Iteration 59 report (2026-12-06)

Plan: [`iter-59.md`](iter-59.md). Output: `experiments/2026-12-06-iter59/output-iter59.txt`. Probe 104. Corpus: the 166 right-hand sides of the repository's own corpus, which contains families of laws on purpose.

| reading | links from limits of constants | limits of random variables (10 repetitions) | real above the maximum |
|---|---:|---|---|
| (a) shape of at least 5 nodes (registered) | 1 | mean 2.2 (2 to 3) | no |
| (b) shape of at least 3 nodes (registered) | 2 | mean 3.0 (1 to 5) | no |
| (c) exact equality with another formula, names included (post hoc) | 2 | mean 0.9 (0 to 2) | no (2 against a maximum of 2) |

Gate (above the maximum of the controls in (a) or (b)): **not met**.

## Power check (the five expected family pairs, named before the run)

| expected pair | recovered |
|---|---|
| relativistic kinetic energy -> `1/2 m v^2` | **yes**, exactly (c -> oo gives `mech.kinetic_energy`) |
| relativistic momentum -> `m v` | **yes**, exactly (gives `mech.momentum`) |
| Lorentz factor -> 1 | excluded by construction (a limit that is a number is not a link) |
| relativistic Doppler -> classical Doppler | not present as a pair in the corpus |
| Planck law -> Rayleigh-Jeans | not present in the corpus (no Planck law) |

Two of five recovered; the other three are not recoverable by the procedure on this corpus.

## Reading

- The finder works as a tool: it finds exactly the two Einstein-to-Newton pairs that the corpus contains, with the correct variables, and nothing physically wrong in reading (c). In reading (c) the random-variable control also reaches 1 link in most repetitions, so the gate (strictly above the maximum) is not met at these counts; a count of 2 against 0.9 on average is suggestive and not a result. The statistical test has no power with two true pairs in 166 formulas.
- Together with iteration 58, the layer-3 situation is: the instrument exists, finds the expected Newton and Coulomb limits, and is data-limited. What is needed is a corpus organised as families (each law with its limits and its parent), not more testing on collections of single formulas. That corpus, a few dozen families, is small enough to write by hand and is the next piece of real work in this line.

## Next

```mermaid
graph TD
  I59([iter 59: the finder recovers the expected Newton pairs, no power for a test]) --> I60[60 write a family corpus: 30 theory families with their limits, as sympy; 'known parent' recorded independently of the finder]
  I60 --> I61[61 recall and precision of the finder on it, with the random-variable control and a registered recall target]
```
