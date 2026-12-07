# Plan of work after iteration 121, as a tree (2026-12-07)

> **Status (2026-12-07, after iteration 155):** history. The live plan is [`plan-graph.md`](plan-graph.md); the process is [`framework-core.md`](framework-core.md).

The programme of [`analysis-120.md`](analysis-120.md), section 7, written out as a tree: branches, sub-branches, leaves. A leaf is one piece of work with a condition that says when it is done. A node marked **DECISION** has more than one way out, and the ways out are written before the work. Nothing here is a result. Each lettered branch becomes an iteration with its own plan file, committed before its run; this page does not replace those plans.

```mermaid
graph TD
  R[root: close the three questions as far as this repository can] --> Z[0 rules on every branch]
  R --> A[A formulas: replication on QUDT, iteration 122]
  R --> B[B numbers: scale sensitivity, iteration 123]
  R --> C[C framework: content of the Standard Model, iteration 124]
  R --> E[E watch list, no computation]
  R --> F[F decisions of the owner, in parallel]
  R --> X[X closed branches, kept so they are not reopened]
  A --> A1[A.1 preparation] --> A2{A.2 parser gate and power table} 
  A2 -- adequate --> A3[A.3 registered tests, one run] --> A4{A.4 reading, written first}
  A2 -- not adequate --> A9[reported as inadequate, no test run]
  A4 --> D[D one report, iteration 125]
  A9 --> D
  B --> B1[B.1 lists fixed] --> B2[B.2 gate] --> B4[B.4 matrix and weighted graph] --> D
  C --> C1[C.1 space defined] --> C2[C.2 questions registered] --> C4[C.4 counts] --> D
  F -.-> A6[A.6 further sources]
  E -.-> T[a trigger opens one iteration]
  D --> S[stop rule]
```

## 0. Rules that hold on every branch

- 0.1 The plan, with gates, nulls and the reading of every outcome, is written and committed before the run.
- 0.2 A replication states its power before it runs; a source below the size for 80% power is reported as inadequate before the run, not as a failed test after it.
- 0.3 A null is built like the target: same vocabulary, same sizes, same rounding.
- 0.4 Every search goes into `experiments/probes.md` with the number of tries.
- 0.5 Anything read after seeing a result is labelled post hoc and carries no gate.
- 0.6 Nothing enters `findings/` without one step that brings information from outside the run (rule 16).
- 0.7 `python scripts/audit_docs.py` clean and the tests passing before every merge.
- 0.8 After each branch: a status for the owner in Polish with a graph of what is next.

## A. Formulas: replication of F005 to F007 on the QUDT definitions (iteration 122)

Depends on: nothing. Size: the largest of the three. Why first: it is the only step that can change the answer on the first page of the README.

- **A.1 Preparation** (no statistic of the formulas is looked at in this part)
  - A.1.1 The symbol map
    - A.1.1.1 Add the QUDT vocabulary of constants to `data/qudt/` with source, date, licence and checksum.
    - A.1.1.2 Map glossed symbols to quantity kinds and constants by name; report the share mapped (62% before the constants).
    - A.1.1.3 Rule written first for a gloss that matches two quantity kinds: the symbol is left unmapped.
  - A.1.2 The parser from LaTeX to an expression
    - A.1.2.1 Start from the parser of iteration 91, with its erratum (E and I are variables).
    - A.1.2.2 Write, before parsing, what is skipped: integrals, derivatives, vectors, phasors, time-dependent forms; report how many are skipped.
    - A.1.2.3 Planted check: equations with known trees, written in the notation of the QUDT definitions; gate: at least 95% recovered exactly.
  - A.1.3 The list of equations, frozen
    - A.1.3.1 Rule that names no equation: every quantity kind with a LaTeX definition that holds an equation; the first equation of the definition.
    - A.1.3.2 Duplicates: quantity kinds that share one definition count once; the rule is written before counting.
    - A.1.3.3 The checksum of the frozen list goes into the plan.
  - A.1.4 The population, stated before the run
    - A.1.4.1 These are definitions of quantities, short (two glossed symbols at the median), many of them plain ratios and products.
    - A.1.4.2 What that does to each test: the power-law share is high by construction, so only its excess over the null counts; exchange symmetry appears in every product, which the redraw null absorbs.
    - A.1.4.3 A failure can come from the population and not from the finding; the report must say so and may not decide which.
- **A.2 DECISION: parser gate and power table** (counts are known, statistics are not)
  - A.2.1 For each test: the number of usable equations, the power at the first source's effect and at half of it.
  - A.2.2 Out 1: a test with power of at least 80% is run with a gate.
  - A.2.3 Out 2: a test with less is run and reported with its power, and cannot fail or pass.
  - A.2.4 Out 3: the parser misses its gate, or fewer than 33 dimensioned equations remain: no test is run and the source is reported as inadequate.
- **A.3 The registered tests, one run**
  - A.3.1 Exchange symmetry (F007): eligible formulas against a redraw of variables within their dimension; gate: above the 97.5th percentile. Needs 33 formulas.
  - A.3.2 Shape-level transfer of shared pieces (F005): the dictionary learned on the 100 Feynman formulas applied to the QUDT equations, and the reverse; null: shuffled operators. Needs 10 formulas.
  - A.3.3 Exact limit links (F006): links inside the QUDT set against 15 relabelled copies; gate: above the null maximum. Needs 48 to 237 formulas, depending on that maximum.
  - A.3.4 Power-law share (F007): against a shuffle that needs no units on the whole set, and against the redraw within dimension on the dimensioned part. Needs 246 formulas.
  - A.3.5 Scaling beyond units (F007): only if the dimensioned set reaches 136 formulas; otherwise recorded as not run.
  - A.3.6 The pi census (F008): not run; six equations with pi against 38 nodes needed. Recorded as such.
  - A.3.7 Unit-fixed share (the withdrawn F001), secondary and without a gate: is the share again below its vocabulary null, as in the first source (26% against 48%)?
- **A.4 DECISION: reading, written before the run**
  - A.4.1 Every adequate test met: F005 and F007 are stated as holding in two sources of different kinds; F006 according to its power.
  - A.4.2 Mixed: each finding carries a status per source; the population difference is named as a possible cause and not asserted.
  - A.4.3 None met: the findings are scoped to one family of textbooks; the answer on the first page of the README is changed to say so.
  - A.4.4 In every case F008 stays within one source.
- **A.5 Afterwards**
  - A.5.1 Update `findings/`, `summary.md`, the probe log and the README.
  - A.5.2 No further test on the QUDT set after its results are seen, except labelled post hoc readings.
- **A.6 Further sources** (each needs the owner; none blocks A.1 to A.5)
  - A.6.1 Wolfram `FormulaData` (needs F.1): count the formulas; if at least 246, the same battery on a set of laws and not of definitions.
  - A.6.2 OpenStax key equations (needs F.2): not touched without the publisher's permission.
  - A.6.3 A source for F008: opened only if a source with at least 38 pi nodes turns up.
  - A.6.4 Held: a derivation graph of the corpus (which formulas are one law), for an effective sample size.
  - A.6.5 Held: equations of motion written by others (ODEBench, dysts); needs a finder of symmetries of a vector field, which does not exist.

## B. Numbers: the scale sensitivity table (iteration 123)

Depends on: nothing. Size: medium. What it gives: the dependency graph of the owner's question with a number on every arrow.

- **B.1 Lists fixed before any exponent is computed**
  - B.1.1 About twenty observables from atoms to stars: binding energy and size of hydrogen, the proton mass, the mass difference of neutron and proton, the pion mass, the binding of the deuteron, the size and binding of nuclei, the energy and length of a chemical bond, the largest atom, the mass scale of stars, the Chandrasekhar mass, the lifetime of a star.
  - B.1.2 For each observable the textbook scaling formula and where it comes from: a file in this repository, or memory (tagged).
  - B.1.3 The inputs: the 32 pure numbers and the unit mass.
  - B.1.4 The measure: the exponent d ln(observable) / d ln(input); an input "matters" for an observable above 0.1 in absolute value.
- **B.2 The gate, written first**
  - B.2.1 Expected: at most eight inputs matter for any observable on the list.
  - B.2.2 If more: the decoupling picture of iteration 118 is wrong for this list, and that is the result.
  - B.2.3 Expected as a second reading: at least eighteen inputs matter for none (iteration 112 found eighteen that feed no dynamical relation).
- **B.3 Checks of the instrument**
  - B.3.1 Every scaling formula passes the dimension check of `seed`.
  - B.3.2 Where the repository has values, the formula is checked numerically (hydrogen against CODATA).
  - B.3.3 Two known cases come out: the proton mass follows the strong scale and hardly the quark masses; the neutron-proton difference depends on the down-up mass difference and on alpha with opposite signs.
- **B.4 What is produced**
  - B.4.1 The matrix of observables against inputs.
  - B.4.2 Its rank: how many combinations of inputs the listed world depends on.
  - B.4.3 The list of silent inputs.
  - B.4.4 The arrows with their exponents added to `constants-map.md`.
  - B.4.5 A table of which threshold of iteration 114 (largest atom, hydrogen, deuteron) moves with which input.
- **B.5 Reading**: analytic bookkeeping, not a finding; formulas from memory are tagged; the list of observables is a choice and is said to be one.
- **B.6 Held leaves**
  - B.6.1 Drift of constants in time: a table of published bounds, literature only.
  - B.6.2 The Higgs self-coupling at the Planck scale: needs the published formulas read from their source; then the bookkeeping of inputs gained and lost, as in iteration 116.

## H. A map of the conditions for hydrogen and deuterium (proposed by an external review, 2026-12-07; done in iteration 125)

Depends on: the erratum of iteration 115 (charges) and iteration 123 revision 2 (margin). Axes: alpha, (m_d - m_u)/Lambda_QCD, (m_u + m_d)/(2 Lambda_QCD), m_e/Lambda_QCD. For each point three questions: the charge of the system in a chosen theory (derived, erratum 115); whether hydrogen is stable against electron capture (approximate, iteration 123, to be compared with the published lattice boundary of Borsányi et al. 2015); whether proton and neutron form a bound deuteron (only the measured value 2.2246 MeV so far; its dependence on the pion mass and the strong coupling must come from published effective-field-theory or lattice results, read from the source before use). Kind: bookkeeping with literature inputs; registered before computing.

**Literature read (probes 157 and 158, 2026-12-07).** (1) The stability boundary of Borsányi et al. 2015 is shown only in Figure 3; neither text nor caption gives a multiple of alpha or of m_d - m_u, so gate H-G1 (compare our thresholds with theirs) needs the figure itself, which was not seen (the PDF could not be read by the tool; the arXiv HTML has the figure as an image). What the text does give: total 1.51(16)(23) MeV, QCD 2.52(17)(24), QED -1.00(07)(14), and inverse beta decay sets in at a splitting of 0.511 MeV. The coefficients of iteration 114 are therefore sourced. (2) For the deuteron no source read gives a binding energy against pion mass with a usable uncertainty; the chiral EFT with low-energy theorems and the lattice results disagree about the trend above the physical mass, and the one prediction below it (unbound near 50 MeV) rests on a linear ansatz. **H-G2 is not met on the present reading:** the deuteron axis of the map is marked not computed unless a source with an uncertainty is found (candidates to read: the NPLQCD and CalLat two-nucleon papers, and nuclear-physics work on the anthropic window of the deuteron). Consequence for the plan: branch H as the reviewer proposed it (three answers per point) can deliver two of the three; the third stays open and is said to be open.

## C. Framework: how special the content of the Standard Model is (iteration 124)

Depends on: nothing. Size: medium. Kind: exact enumeration, no statistics and no data.

- **C.1 The space, defined before enumerating**
  - C.1.1 Group: SU(3) x SU(2) x U(1), and SU(N) x SU(2) x U(1) for the colour question.
  - C.1.2 Multiplets: colour singlet, triplet or antitriplet; weak singlet or doublet; up to a fixed number of multiplets; hypercharges solved from the anomaly conditions.
  - C.1.3 Only chiral sets (no pair that could have a mass without the Higgs field).
  - C.1.4 What counts as the same set: relabelling, overall normalisation, conjugation.
  - C.1.5 (added after an external review) The unit of the result is fixed first: a set of representations, a family of hypercharge assignments, or one solution after the normalisation Y_H = 1/2. Shares are quoted per unit, never mixed.
  - C.1.6 (added) Stated in advance: how the Higgs couplings are treated (which Yukawa terms must exist), the global SU(2) anomaly, the identification of relabelled fields, and whether several generations are allowed to cancel anomalies among themselves. A minimality claim holds only inside the chosen set of representations.
  - C.1.7 (added) Control cases from the erratum of iteration 115 (`experiments/2026-12-07-erratum115/`): the hydrogen and deuterium charges in the standard assignment, with a B - L admixture and with an L_e - L_mu admixture (0 and 0; 0 and epsilon; epsilon and epsilon).
- **C.2 Questions registered first, each a yes or no for a set**
  - C.2.1 Free of anomalies with a hypercharge that is not zero everywhere.
  - C.2.2 One scalar doublet gives a mass to every fermion.
  - C.2.3 Baryon number comes out conserved up to dimension 4.
  - C.2.4 The set fits a simple group.
  - C.2.5 Minimality: is the observed generation the smallest set with C.2.1 and C.2.2?
- **C.3 Checks of the instrument**
  - C.3.1 Reproduce iterations 114 and 115: hypercharges unique up to relabelling; every odd number of colours passes.
  - C.3.2 Reproduce the counts of the analysis note: 3 of 45 terms, 22 of 190 at dimension 6.
  - C.3.3 A planted case: the known one-parameter family with a neutrino singlet is found.
- **C.4 What is produced**
  - C.4.1 The number of sets by size.
  - C.4.2 The share of sets with each property, and with all of them.
  - C.4.3 Where the observed set sits.
  - C.4.4 The statement on three colours under unification, registered as a check (already computed in the note).
- **C.5 DECISION: reading, written first**
  - C.5.1 The observed set is the only small one with all properties: its content is forced by the properties, and the properties become the question.
  - C.5.2 It is one of several: the content is not special, and that is recorded.
  - C.5.3 Either way a search of the literature comes before any claim that the count is new; uniqueness results of this kind exist (memory).
- **C.6 Closed leaves**: the number of generations (no condition known beyond a minimum of 3 for CP violation and a maximum of 8); the dimension of space (literature).

## D. The report (iteration 125)

Depends on: A, B and C.

- **D.1 Content**
  - D.1.1 What was asked, as three questions.
  - D.1.2 The eight findings and what became of each.
  - D.1.3 The ladder: what is mathematics, what is forced, what is conditional, what is free.
  - D.1.4 The negatives and the errors, with how each was found.
  - D.1.5 The watch list.
  - D.1.6 Limits.
- **D.2 Consistency**
  - D.2.1 Every number in the report traced to a saved output.
  - D.2.2 The audit script extended to check those references.
- **D.3 Prior art, deeper than the first pass**
  - D.3.1 Compression of a corpus of laws against nulls.
  - D.3.2 Replication planned by power on formula corpora.
  - D.3.3 Counts of what a gauge symmetry allows (expected: fully known).
- **D.4 Items of the owner folded in**: the name, the visibility of the repository.
- **D.5 The stop rule recorded**: no further numerical search on the inputs unless a trigger of branch E fires.

## E. Watch list (no computation; each trigger opens one iteration, plan first)

- **E.1 The tau mass**
  - E.1.1 Registered: 1776.9690 MeV if Koide's relation is exact; now 1776.86 +- 0.12.
  - E.1.2 Trigger: a measurement with an uncertainty of 0.05 MeV or less.
  - E.1.3 Within 2 sigma: the look-elsewhere probability is recomputed at the new precision. Beyond 3 sigma: Koide is closed as a coincidence.
- **E.2 Neutrinoless double beta decay**: seen, the unique dimension-5 term is supported as the origin of neutrino mass.
- **E.3 Proton decay**: seen, the unification branch is reopened with its scale measured.
- **E.4 An axion** with a decay constant of 3e11 to 9e11 GeV: the node of iteration 116 becomes real and the count of inputs is redone.
- **E.5 A cosmological term that varies in time**: the count of 33 is redone.
- **E.6 Alpha from a third method**: the list of non-closures is updated.
- **E.6a Vacuum stability** (added by the review of iteration 128; numbers to be read at the source): the top mass and alpha_s decide whether the Higgs potential is stable up to the Planck scale; a relation between two inputs with a mechanism.
- **E.6b The lepton mixing angle theta_12 and the smaller neutrino splitting** from JUNO (added by the same review).
- **E.7 When to look**: at each new review of particle data and each new adjustment of the constants, or when the owner asks.

## F. Decisions of the owner (in parallel; none blocks A to D)

- F.1 A Wolfram account and licence: opens A.6.1.
- F.2 A request to OpenStax for permission: opens A.6.2.
- F.3 A second analyst who sets gates without seeing the target: opens the one question `lessons.md` could not answer (why the share of failures fell).
- F.4 The name ATLAS and the visibility of the repository.
- F.5 The order of the branches; the default is A, B, C, D.

## X. Closed branches (kept in the tree so that they are not reopened by accident)

- X.1 Longer formulas or a larger GPU. Reopens only if an input is measured to 2.7e-12.
- X.2 Flavour numerology. Reopens only if quark masses are known to better than 4.6e-4, the precision a two-leaf formula needs.
- X.3 Cosmic coincidences. Reopens only with inputs known to better than 1.5e-5.
- X.4 Searches for a list of Lagrangians written by others. Reopens only if one is published.
- X.5 More work on the project's own corpus as evidence. Does not reopen: it is not independent by construction.
- X.6 Cross-domain analogy of forms (F004). Reopens only on a corpus balanced across domains by someone else.

## Order and stop

A, B and C do not depend on one another; the default order is A, then B, then C, because A is the only one that can change a finding. D follows the three. E and F run alongside. After D the numerical part of the project is finished.
