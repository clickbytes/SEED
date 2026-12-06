# Definitions and measures (2026-12-06, after iteration 56)

One page, written because `critical-review.md` found the project had no definition of "shared structure" that a computation could decide.

## The quantity

**Structure in a corpus of laws = bits of description saved.** A law is written as an expression tree. Its raw cost is the number of tokens (operators, variables, numbers) times log2 of the number of token types. A *layer* is any knowledge that lets the same laws be written in fewer bits; its worth is the bits saved, always **measured against a null that gives the same layer a chance to find structure in laws that have none** (a null written before the count).

## Layers measured so far (Feynman set, 100 formulas, plus the 20 bonus formulas where stated)

| layer | what it knows | measure | result | null | iteration |
|---|---|---|---|---|---|
| 0 | nothing | raw tokens x log2(alphabet) | 1,257 tokens, 8,841 bits (100 formulas) | none | 48 |
| 1 | units of the quantities | -log2(share of variable redraws that keep a formula dimensionally homogeneous) | at least 504 bits in 120 formulas, 15.8% of the variable-choice cost; none for pure products | the redraw itself | 56 |
| 1b | units as a *shape* of the law | share of laws with one dimensionless group | 26% (null 40%): laws carry more dimensionless freedom than random consistent sets | vocabulary redraw | 46 |
| 2 | a dictionary of repeated pieces (names) | greedy dictionary, entries of at least 4 nodes | 826 bits (9.3%) in the 100; 355 bits (5.2%) after removing duplicate templates and subsumed formulas | relabelling, 4 bits | 48-49 |
| 2b | the same, by dimension type | typed dictionary | 874 bits; no gain net of its null (804 against 822 bits) | typed relabelling | 51 |
| 2c | the same, by shape only | placeholder for every variable | 261 of 1,257 nodes (20.8%), null 107 | operator shuffle | 54 |
| 3 | parent laws by limits of constants | links between formulas whose limit has the shape of another formula | 1 link (c -> oo from the retarded potential to Coulomb) against 3.0 for random variables; no power on this corpus | random-variable limits | 58 |
| 3c | parent laws, exact limits, all variables | exact limit of one formula equals another | 4 links (3 relations) in 120 formulas against 0 in 15 relabelled copies; finder recall 95% on planted pairs | relabelling | 60-61 |
| 3b | symmetry, equations of motion | exchange and scaling symmetry of formulas (F007); Noether finder on 12 hand-written Lagrangians and a rotation test with total-derivative extension (instrument checks only, iterations 70-72) | 21 vs about 9; 92 vs 85 | occurrence-level reshuffle within dimension | 66-68 |

Transfer: name-level pieces learned on the 100 save nothing on the 20 bonus formulas from other books; shape-level pieces save 24 nodes there (null 1.8, generic algebra) and 190 nodes on the repository's own corpus (null 69; frozen held-out half 49 against 28).

## Rules the project follows because of what went wrong

1. Write the null before the count. (Three headline numbers fell to nulls added late: the near-integer meter criterion, the cross-domain count, the 61% unit-fixed share.)
2. A share is read against its vocabulary null and its law-length strata.
3. A corpus written by the analyst is a replication corpus, not evidence; independence needs a frozen outside list.
4. A result that holds inside one source is reported as such until a second source shows it.
5. Gates are fixed before the run and failures are recorded as failures, including when the failure is of the gate's design.

## What a "seed" would be in these terms

The smallest set of generators (a dictionary of pieces, a symmetry group, a few parent equations, a list of constants) that reproduces the corpus within the bits left over after all layers. Whatever those bits cost beyond the known principles is the project's actual subject. Layers 3 (symmetry, equations of motion, parent laws) are where known physics has most to say and where the project has done nothing yet.
