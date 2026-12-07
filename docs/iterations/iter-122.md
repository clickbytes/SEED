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

## 9. Freeze addendum (written after the preparation gates, before any statistic of the formulas)

Everything below was computed by `experiments/2026-12-07-iter122/prep122.py` and `freeze122.py` (output in `output-freeze122.txt`). No formula-level statistic of F005 to F008 has been computed.

**Revisions before the freeze.** One. The first run of the module read the dimension index `D1` of QUDT as unreadable, which left 66 equations dimensioned; `D1` with every other exponent zero is a quantity of dimension one and is now the zero vector (88 dimensioned). Parser revisions: none. Probe 155 will count one revision as one try.

**Gates.**

| gate | result |
|---|---|
| G1 planted | 47 of 47 recovered (100%), threshold 95% |
| G1b sample | 30 of 30 correct by my reading, seed 20261301. The parsed list is the same before and after the revision, so no second draw was needed |
| G1c homogeneity | 83 of 88 dimensioned equations homogeneous (94%), threshold 90% |
| G1d size | 83 dimensioned homogeneous equations, threshold 33 |
| G1e mapping reading (added before the freeze, my reading, not a gate in section 3) | of the 38 symbols mapped only after shortening the gloss phrase, 37 are right and 1 is wrong: "surface density of electric charge" was shortened to "surface density" (mass per area). The homogeneity check caught it (equation `J_s = rho_A v`), so it is excluded from T1 and T5 by rule 6. No mapping revision was made |

The five inhomogeneous equations (list I) and what they are, by my reading of the QUDT text: `CharacteristicAcousticImpedance` (the definition says the density is the sound pressure), `ElectricCurrentDensity` (the definition says the density symbol is the electric current density and the velocity symbol is a volume), `ElectronRadius` (the Gaussian form without the vacuum permittivity), `MechanicalSurfaceImpedance` (the definition is that of the mechanical impedance, not of the surface kind), `LinearElectricCurrentDensity` (my mapping error above). Four of five are in the vocabulary text itself; this is an incidental observation, not a result.

**The list.** L = 153 parsed equations of 381 quantity kinds that have a definition holding an equation (193 skipped by rule, 35 failed to parse, listed by reason in the output). H = 83 dimensioned homogeneous equations; I = 5 inhomogeneous.

| list | sha256 |
|---|---|
| kind ids of L (sorted) | `5d70013e488b627a19c32efc3b41f8383db2112120a3ee134616cf52f2b7e14e` |
| kind id and equation text of L (sorted, tab separated) | `131ff6fe56f79c0fbb4d8a9d30576467b54b7aac6e62bef4192477e55bd85fe5` |
| kind ids of H (sorted) | `be2f67b8b979ddc647e4c6bdac38b8cd290f042e9c3b76ab3680a1fa02444d76` |

**Sizes and power** (power if the effect of the Feynman set were true; the rule is: a test is gated only if that power is at least 0.80).

| test | size | size for 0.80 | power at same effect | at half effect | decision |
|---|---|---|---|---|---|
| T1 exchange symmetry | 12 eligible of 83 | 16 eligible | 0.78 | 0.47 | not gated |
| T2 shape-level transfer | 803 nodes in 153 trees | 244 nodes | 1.00 | 1.00 | gated |
| T3 limit links | 153 formulas, 5.1 links expected | 48, 90, 128 formulas for null maximum 0, 1, 2 | 0.99, 0.96, 0.88 for null maximum 0, 1, 2; 0.75 for 3 | | gated if the 15 relabelled copies give a maximum of 2 or less, else not gated |
| T4 power law in some variable | 153 formulas | 246 | 0.64 | 0.32 | not gated |
| T5 scaling beyond units | 83 | 136 | 0.69 | 0.41 | not gated |
| T6 pi census | 3 pi nodes | 38 | | | not run |

**Consequence under the reading rule of section 6, stated now.** At most two tests, T2 and T3, can pass or fail on this source. T1, T4 and T5 are run and reported with their power and can neither pass nor fail; F007 therefore cannot be confirmed or refuted by the QUDT list, whatever the numbers say. This is a limit of the source (definitions of quantities are short: 110 of 153 formulas have two variables), not a result.

**Battery settings.** Random seed 20261302. G0 reproduction tolerances, fixed now: exchange symmetry 23 of 57 exactly; scaling beyond units 39 of 117 within one; F005 saving 261 of 1,257 nodes exactly and its null mean within 15 of 107; F006 4 links in 3 relations with a null maximum of 0 in 15 relabellings; power laws 92 of 120 within 2 and null mean within 3 of 85. If G0 fails, the battery is not run on the QUDT list until the difference is explained and recorded. The functions of the battery are copied from the scripts of iterations 54, 61, 91 and 99 into `battery122.py`, with the dimension table passed per equation (QUDT symbols are not unique across equations).

**G0 run (before any QUDT number was looked at).** The four reproduction parts ran on the Feynman and bonus formulas (`output-battery122-g0-*.txt`). The first run of two parts reported FAIL for reasons of my own specification, found at once and corrected before any QUDT part was run:

1. The check "formulas that return a result" in the scaling test had tolerance 0 in the code; the addendum above says "39 of 117 within one". The real statistic (39) reproduced; which single formula returns no result depends on the random sample points (118 in the first run, 117 in the second). Tolerance set to one, as written.
2. The expected null mean of 85 for the power-law share belongs to the null of iterations 66 to 68 (occurrence-level shuffle within the dimension class), not to the leaf shuffle of iteration 91 that the plan names for T4 on QUDT. The first G0 run compared the wrong pair (leaf null 74.6 against 85). The part now reports both: the dimension-class null reproduces (84.6 against 84.8) and the leaf null on the Feynman set (75.0) is recorded as the baseline for the null T4 uses. The T4 null stays the leaf shuffle fixed in the plan; the dimension-class null on list H is added as a secondary reading.

Result: G0 PASS on all four parts. Exchange symmetry 23 of 57 (null 9.8), scaling beyond units 39 of 117 (null 30.6), shape dictionary 261 of 1,257 nodes (null 107) and 24 nodes on the 20 bonus formulas (null 1.8), exact limit links 4 (null maximum 0 in 15), power laws 92 of 120 (dimension-class null 84.6).
