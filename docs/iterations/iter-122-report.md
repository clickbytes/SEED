# Iteration 122 report (2026-12-07): replication of F005 to F007 on the QUDT definitions

Plan: [`iter-122.md`](iter-122.md), committed before any statistic of the formulas (commit a5c5d51), with the freeze addendum (section 9: gates, hashes, power table) committed before the battery (commits 333f744 and 24b49f3). Code: `src/seed/qudt.py`, `tests/test_qudt.py`, `experiments/2026-12-07-iter122/` (`prep122.py`, `freeze122.py`, `battery122.py`, `post122.py`, outputs). Probe 155. One run of the battery on the frozen list.

## The list

| step | count |
|---|---|
| quantity kinds in the QUDT vocabulary | 1,242 |
| with a definition holding an equation (the reader of this iteration also reads triple-quoted definitions; iteration 121 counted 371) | 381 |
| skipped by the rules of section 2 (integrals, derivatives, sums, vectors, phasors, multi-letter subscripts, duplicates) | 193 |
| failed to parse | 35 |
| **parsed (list L)** | **153** |
| dimensioned (every symbol mapped to a dimension vector) | 88 |
| **homogeneous (list H)** | **83** |
| inhomogeneous (list I, excluded from T1 and T5 by rule) | 5 |

Gates before the freeze: planted recovery 47 of 47 (G1, threshold 95%); my reading of a random sample of 30 parsed equations, 30 correct (G1b, threshold 27); 94% of the dimensioned equations homogeneous (G1c, threshold 90%); 83 dimensioned homogeneous equations (G1d, threshold 33). One revision of the module before the freeze (the dimension index `D1` of QUDT means "dimension one"; 66 dimensioned became 88). By my reading, 37 of the 38 symbols mapped only after shortening the gloss phrase are right; the wrong one (`surface density of electric charge` read as `surface density`) was caught by the homogeneity check. Four of the five inhomogeneous equations are inhomogeneous in the QUDT text itself (for example `J = rho v` with `rho` glossed as the electric current density and `v` as a volume): an incidental observation about the vocabulary, not a result.

## G0: the instrument on the Feynman set

All four parts reproduce the earlier numbers: exchange symmetry 23 of 57 (null 9.8), scaling beyond units 39 of 117 (null 30.6), shape dictionary 261 of 1,257 nodes (null 107) and 24 on the 20 bonus formulas (null 1.8), exact limit links 4 (null maximum 0 in 15), power laws 92 of 120 (null 84.6 with the null of iterations 66 to 68). Two first-run FAILs were errors of my own specification of the check (a tolerance narrower than the plan's wording; the wrong null for the expected value 85), corrected before any QUDT part ran and recorded in section 9 of the plan.

## Results, one run (random seed 20261302)

| test | finding | power (frozen) | gated | result | reading |
|---|---|---|---|---|---|
| **T2** shape-level transfer | F005 | 1.00 | **yes** | the dictionary learned on the 100 Feynman formulas saves **322 of 803 nodes** on the QUDT trees; null (100 operator shuffles) 87.4 [60, 119] | **pass** |
| **T3** exact limit links | F006 | 0.96 at null maximum 1 | **yes** (null maximum 1, at most 2) | **0 links** in 153 formulas; null 0 to 1 in 15 relabelled copies; the first source's rate predicts 5.1 | **fail** (probability of 0 links at the first source's rate: 0.006) |
| T1 exchange symmetry | F007 | 0.78 | no | 2 of 12 eligible; null 1.0 [0, 2] | neither passes nor fails |
| T4 power law in some variable | F007 | 0.64 | no | 135 of 153 (88%); leaf null 96.7 [86, 107]. Secondary, list H and the dimension-class null of iterations 66 to 68: 73 of 83 against 68.8 [66, 72] | neither passes nor fails |
| T5 scaling beyond units | F007 | 0.69 | no | 19 of 83; null 13.9 [11, 17] | neither passes nor fails |
| T6 pi census | F008 | | not run | 3 pi nodes against 38 needed | none |

Secondary readings of T2 (not gated, labelled so in the output): on the 36 distinct tree shapes 24 against a null of 10.2 [3, 20]; within-corpus saving on the QUDT trees 389 against 320 [306, 335] (the first source: 261 against 107); reverse direction (dictionary learned on QUDT, applied to the 100 Feynman trees) 90 against 24.1 [13, 37].

## What the T2 pass means (post hoc, `post122.py`, no gate)

The pass is real by its rule and **almost all of it is one entry**: of the 322 nodes saved, 292 come from the quotient of two quantities (`a / b`), 30 from the other 18 entries. The quotient is in 48% of the QUDT formulas and in 5% of the Feynman formulas, because definitions of quantities are mostly ratios and products. Without the quotient entry the transfer is 30 nodes against a null of 20.2 [11, 29] (on distinct shapes 16 against 7.8 [3, 15]): above the 97.5th percentile by one node. So the shared pieces of F005 transfer in the sense that a ratio is a shared piece, which the first result already said about the idioms that transfer to the 20 bonus formulas (a difference, a ratio, a difference of squares); anything beyond that is at the edge of the null.

## Reading under the rule written before the run

Gated tests were mixed, so each finding gets a status per source and the population difference is named as a possible cause, not asserted.

- **F005:** holds in two sources by its gated test; the transfer is dominated by the ratio shape, and the specific physical pieces (Lorentz, Planck, Doppler factors) do not occur in definitions of quantities.
- **F006:** **not replicated.** The gate had power 0.96 and the result was 0 links. The file's own withdrawal condition ("a second independent corpus giving no more links than its relabelled null") is met. Possible cause, not tested: a definition is rarely the limit of another definition, so the population has almost no parent and child pairs. F006 stays as a description of one corpus of laws (4 links, 3 relations) and is no longer a statement about laws in general.
- **F007:** cannot be confirmed or refuted by this source (three tests under the power threshold). The three numbers point the same way as the first source (exchange 2 of 12, power laws 88% against 77%, scaling 19 of 83 against a null of 13.9), and the power-law share is high by construction in a population of products and quotients.
- **F008:** still within one source.

The answer on the first page of the README does not change (nothing new was found); the table of standing changes for F005 to F007.

## Limits

One analyst; the gloss mapping works by name and leaves symbols that match two kinds unmapped; the parser is not a full LaTeX reader (193 definitions skipped by rule, 35 failed); the sample audit and the mapping reading are my own; the power table uses the first source's effect sizes, which overstate them if that result was partly luck; the population is definitions, not laws, so a failure may belong to the population; one run, one seed.

## Not done

T6 (no source); the second reading of T3 by hand (the 15 relabelled copies gave at most one link, so there was nothing to read); the four QUDT definitions that are wrong in the vocabulary text were not reported to its maintainers (the owner's decision).
