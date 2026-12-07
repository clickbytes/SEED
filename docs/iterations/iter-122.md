# Iteration 122 plan (2026-12-07): replication of F005 to F007 on the QUDT quantity-kind definitions

Branch A of [`../plan-tree.md`](../plan-tree.md). The source was shown feasible in [iteration 121](iter-121-report.md) (counts only). This plan is committed **before any statistic of the QUDT formulas is computed**: before the exchange-symmetry count, the dictionary saving, the limit links, the power-law share or the scaling count. Two things are looked at during preparation and are allowed to move the parser: parse success counts and the planted check. Everything that follows the freeze (section 4) is fixed.

## 1. Question and population

Do three results measured on textbook formulas (F005 shared pieces, F006 exact limit links, F007 exchange symmetry, power-law and scaling structure) hold on formulas written by other people for another purpose: the defining equations of the 1,242 quantity kinds of the QUDT vocabulary (CC BY 4.0, `data/qudt/`, sha256 in `data/README.md`)?

**The population is different, and the plan says so before the run.** These are definitions of quantities, short (median of two glossed symbols), many of them plain products and quotients, written to define a quantity and not to state a law. Consequences registered now: (a) the share of power laws is high by construction, so only its excess over the null counts; (b) a failure can come from the population and not from the finding, and the report may name that as a possible cause but may not decide it; (c) a pass shows that the structure is not a property of the textbook family alone; it does not show that it holds for all laws.

## 2. The list, defined by rules that name no equation

1. **Selection.** Every quantity kind with a `qudt:latexDefinition` that contains an equation; the first fragment (between dollar signs, or the whole string when it has none) that contains `=`. Left-hand side must be one symbol after parsing.
2. **Duplicates.** Two quantity kinds whose first equation is the same string after cleaning count once. Formulas equal up to renaming of symbols are **not** duplicates (as in the Feynman set). For F005 a second reading removes duplicate templates (same shape), as iteration 49 did.
3. **Skipped without parsing** (counted and listed by reason): integrals, derivatives, sums and products, vectors, tensors, phasors, hats and bars, time-dependent forms, `\text` and multi-letter subscripts of the kind skipped in `experiments/2026-12-06-iter91/extract91.py`, plus the word list `HARD` of `experiments/2026-12-07-iter121/qudt121.py`.
4. **Parser.** `sympy.parsing.latex.parse_latex` (needs `antlr4-python3-runtime==4.11.1`, now the optional dependency `latex` of `pyproject.toml`; before this iteration it ran only from a temporary folder of an earlier session). Cleaning rules from iteration 91. Known case to be handled and checked: Euler's number written `e^{...}` is read as a symbol and must be turned into `\exp`.
5. **Dimensions.** The defined quantity has the dimension vector of its quantity kind. Every other symbol takes the dimension vector of the quantity kind or physical constant named in the gloss "where $x$ is ..." (name match, case-insensitive; the constants vocabulary `data/qudt/VOCAB_QUDT-CONSTANTS.ttl` is used through its `hasQuantityKind`). A symbol that matches two kinds or none is unmapped, and an equation with an unmapped symbol is **not dimensioned** (it still enters the formula-level tests). QUDT vectors `A E L I M H T D` are converted to the project's `(M, L, T, I, Th, N)` by `M=M, L=L, T=T, I=E, Th=H, N=A`; equations with a nonzero luminous-intensity exponent or a dimensionless index are not dimensioned for the dimension tests and are counted.
6. **Inhomogeneous equations** (dimension check fails although all symbols are mapped) point to a parse or mapping error: they are excluded from the tests that use dimensions (T1, T5) and kept in the formula-level tests (T2 to T4), and their number is reported.

## 3. Preparation gates (no statistic of the formulas)

| gate | rule | consequence of failing |
|---|---|---|
| **G1** planted | at least 40 equations written by me in the notation of the QUDT definitions (including `e^{...}`, `\frac`, subscripts, Greek letters, `\ln`, powers) are recovered as the exact expression: at least 95% | the parser is revised and the planted set re-run; revisions are counted as tries and disclosed |
| **G1b** sample | 30 parsed equations drawn at random (seed 20261301) after the parser is frozen, tree compared with the LaTeX **by me** (my own reading): at least 27 correct | a revision, a new sample with the next seed, tries counted |
| **G1c** homogeneity | at least 90% of the dimensioned equations are dimensionally homogeneous | the mapping is revised before the freeze; below 90% after two revisions the dimension tests are not run |
| **G1d** size | at least 33 dimensioned homogeneous equations | otherwise no test is run and the source is reported inadequate |

## 4. Freeze (second commit, before the battery)

The module `src/seed/qudt.py` and the planted test are frozen; the list of equations (identifiers and a sha256 of the sorted list), the counts per section 2 and the power table are written into an addendum of this plan and committed. After the freeze no rule of sections 2 and 3 is changed. The power table is computed by `power122.py` from the counts, with the first source's effect sizes and with half of them, using the functions of `experiments/2026-12-07-analysis120/power.py`.

## 5. Tests (one run, after the freeze)

| id | finding | statistic | null | gate | gated only if |
|---|---|---|---|---|---|
| **G0** | instrument | the battery applied to the Feynman 120 reproduces earlier numbers: exchange 23 of 57 (iteration 99), scaling beyond units 39 of 117, F005 within-corpus saving 261 of 1,257 nodes, F006 4 links in 3 relations, power laws 92 of 120 within 2 | the earlier null intervals | all must match before any QUDT number is looked at; a mismatch means the copy of a function is wrong and is fixed first | always |
| **T1** | F007 exchange symmetry | formulas with a swap of two same-dimension variables that leaves the formula unchanged, among eligible (two variables of equal dimension) | 100 redraws of variables within their dimension class | above the 97.5th percentile | power of at least 80% at the first source's effect (40.4% against 17.4%, needs about 16 eligible formulas) |
| **T2** | F005 shape-level pieces | nodes saved on the QUDT trees by the dictionary learned on the 100 Feynman formulas (`learn`, `apply` of iteration 54) | 100 operator shuffles (`shuffle_ops`) | above the 97.5th percentile | total nodes at least 244 (the 10-formula size of the power table); secondary, no gate: the reverse direction (dictionary learned on QUDT, applied to the Feynman 100) and the reading with duplicate templates removed |
| **T3** | F006 exact limit links | links between formulas of the set by limits of one variable to 0 or infinity (`links` of iteration 61, 20 s per limit) | 15 relabellings drawn with the usage weights of the variables; **the 15 copies are computed first** | real count above the null maximum | the number of formulas reaches the size the table gives for that null maximum (48 for 0, 128 for 2, 237 for 5; the table of `power122.py` covers every value) |
| **T4** | F007 power law in some variable | formulas that are a pure power law in one variable (`powerlaw` of iteration 91) | 100 leaf shuffles | above the 97.5th percentile | at least 246 formulas |
| **T5** | F007 scaling beyond units | formulas with one more scaling symmetry than their units give (`extra` of iteration 99) | 100 redraws within dimension | above the 97.5th percentile | at least 136 dimensioned homogeneous formulas |
| **T6** | F008 pi census | none | none | not run | at least 38 pi nodes; QUDT has 6 equations with pi |

A test that is not gated is still run and reported with its power, and **it can neither pass nor fail**. The rank in the null is reported for every test.

## 6. Reading rule, written before the run

- All gated tests met: F005 and F007 (and F006 where gated) are stated as holding in two sources of different kinds; the scope sentence says definitions of quantities and textbook formulas, not all laws.
- Gated tests mixed: each finding carries a status per source; the population difference is named as a possible cause and not asserted.
- No gated test met, or none gated: the findings are scoped to one family of textbook formulas, the answer on the first page of the README is changed to say so, and the report says whether the cause is size or result.
- F008 stays within one source in every case (T6 not run).
- No further test on the QUDT set is run after its results are seen except readings labelled post hoc.

## 7. Records after the run

`findings/F005` to `F007` (status per source), `findings/README.md`, `docs/summary.md`, `docs/leads.md`, `docs/negatives.md` for any gate not met, `experiments/probes.md` (row 155, with the number of parser revisions as tries), the README table and its top answer, `docs/timeline.md`, `docs/CHANGELOG.md`, `docs/owner-checkpoint.md`, the test count where it appears.

## 8. Limits written now

One analyst; the gloss mapping is by name and drops symbols that match two kinds; the parser is not a full LaTeX reader; the sample audit is my own reading; the power table uses the first source's effect sizes, which overstate them if that result was partly luck, hence the second column with half of them; the dictionary of T2 was learned on the first source, so its transfer to short definitions tests idioms and not the bigger pieces; a source whose formulas were written to define quantities may behave differently from laws for reasons this test cannot separate.
