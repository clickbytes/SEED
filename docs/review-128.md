# Review of the whole project after iteration 127 (iteration 128, 2026-12-07)

Asked by the owner: examine everything, review the project, say what was overlooked and where to look next. This page is a review, not a result. Method: the report, summary, analysis, synthesis, findings, leads, negatives, plan tree and probe log were read in full; seventeen web searches checked candidate omissions against their sources (abstract pages and search summaries only: **no paper named below was read in full for this review**); two computations were made (`experiments/2026-12-07-review128/`: a count and a rerun of 40 stored scripts). Tags: **[checked]** seen at the source today; **[computed]** run for this review; **[memory]** not checked.

## 1. Verdict in six lines

1. The method is sound and better than the results it protects: gates before runs, nulls, a record of failures, errata. Nothing in this review overturns the answer on the first page.
2. The largest omission is **prior art for the "other universes" branch** (iterations 114, 123, 125, 127). The window of the Higgs vev in which nuclei and hydrogen exist has been published since 1997; iteration 127 recomputed it without citing it and with a weaker criterion, and its upper edge (2.4) differs from the published one (1.64).
3. The **layer where physics says the structure lives** (symmetry of equations of motion and of the Lagrangian) is still unmeasured after 127 iterations. It was named as the main omission in iteration 44. Exact tools for it exist in the literature and were not known to the project.
4. **Project-wide statistics were never done.** The probe log's own rule (read every p-value against the number of probes) was not applied, and several nulls cannot resolve the p-values the gates assume.
5. **Outside readers find errors at a high rate.** Two external reviews looked at five documents and found at least eight substantive errors; about 120 iterations have had no outside reader.
6. One property not asked in iteration 124, compatibility with the Z6 quotient of the gauge group, **does single out the Standard Model skeleton** in the enumerated space (post hoc, and known in substance since 1991; section 5).

## 2. What holds up

- F003 (no short formula, with measured power) and the information budget that closes longer searches (analysis after iteration 120, section 3.2).
- F005 as a measurement of known structure, with its second source and the honest note that the transfer is one ratio shape.
- The charge erratum of iteration 115: its B - L family is the one in Allanach, Davighi and Melville (read in full earlier).
- The practice: 109 tests pass, the documentation audit is clean, every failed gate is a row.

## 3. What was overlooked

### 3.1 Literature (all [checked] at abstract level today unless tagged)

| topic | what exists | what it changes here |
|---|---|---|
| the Higgs-vev and quark-mass window for nuclei and hydrogen | Agrawal, Barr, Donoghue and Seckel, hep-ph/9707380 and Phys. Rev. Lett. 80, 1822 (1998): complex elements need v below about 5 times its value; the deuteron unbinds at v/v0 of 1.4 to 2.7 depending on the nuclear model (as summarised by Jeltema and Sher). Jeltema and Sher, hep-ph/9905494: carbon production needs v above 0.90. Damour and Donoghue, arXiv 0712.2968: heavy nuclei unbind if m_u + m_d rises by 64%; with fixed Yukawa couplings **0.39 < v/v0 < 1.64**. Jaffe, Jenkins and Kimchi, arXiv 0809.1647: "congenial" worlds in the space of light quark masses. Donoghue, Dutta, Ross and Tegmark, arXiv 0903.1024. Adams, arXiv 1902.03928 (Physics Reports, about 212 pages): a review of the allowed ranges of alpha, alpha_s, the weak coupling and the masses m_u, m_d, m_e | iteration 127 (vev between 0.50 and 2.4 to 2.7) is a recomputation of this question and does not say so. Its upper edge uses "the deuteron is bound" from one 2026 lattice source; the published edge uses "nuclei are bound" and is lower (1.64). The two are different criteria and the difference is not discussed anywhere in the repository. Iterations 114, 123 and 125 lack the same references. **None of these names appears in the repository.** |
| counts of free parameters | Tegmark, Aguirre, Rees and Wilczek, astro-ph/0511774: 31 dimensionless parameters (26 in the Lagrangian, 5 cosmological), with a table expressing common quantities in terms of them | the count of 33 (28 + 5) and the scale-sensitivity table of iteration 123 have a published counterpart that was not compared |
| statistics of formula corpora | Constantin, Bartlett, Desmond and Ferreira, arXiv 2408.11065 (Phil. Trans. R. Soc. A 384, 2026): operator frequencies in three (later four) corpora, one of them the Feynman Lectures and one Wikipedia's list of equations named after people, follow an exponential law | direct prior art for the formula branch, and **corpora assembled by other people**, which iterations 91 to 122 searched for |
| exhaustive search with description length | Bartlett, Desmond and Ferreira, "Exhaustive Symbolic Regression", arXiv 2211.11461 | prior art for the numerology meter and for `fit.search(mode="mdl")` |
| what symmetry allows, counted exactly | Henning, Lu, Melia and Murayama, arXiv 1512.03433: the number of independent operators of the Standard Model effective theory by dimension from a Hilbert series, with derivatives and field strengths and with equations of motion removed (title: 2, 84, 30, 993, ... from dimension 5, one generation) | the exact version of section 3.1 of the analysis after iteration 120, which counts field-content types of fermion bilinears only |
| the number of generations | Dobrescu and Poppitz, hep-ph/0102010: with two universal extra dimensions the global anomaly requires the number of generations to be a multiple of 3. Garcia-Etxebarria and Montero, arXiv 1808.00009: a Z4 anomaly relates to 16 fermions per generation (with the right-handed neutrino); baryon triality has an anomaly that cancels only for a multiple of 3 generations | "nothing known forces three" (analysis, section 3.5) stays true unconditionally, but conditional derivations exist and belong on rung T2 next to "three colours from unification". Branch C2 was stopped "unless a new condition is proposed"; conditions have been proposed |
| the global form of the gauge group | Hucks (1991, abstract read earlier); Tong, arXiv 1705.01853: every Standard Model field satisfies q = 3 z2 - 2 z3 mod 6, so the group may be divided by Z6 or a subgroup | not among the properties asked in iteration 124; see section 5 |
| a derivation graph of physics | the Physics Derivation Graph project (github.com/allofphysicsgraph): derivations as steps between expressions, stored as CSV or JSON; a proof of concept of unknown size | leaf A.6.4 of the plan tree ("a derivation graph of the corpus", never built) has an outside source to try |
| physics formalised in a proof assistant | HepLean / PhysLean (arXiv 2405.08863): Lean 4 library with the anomaly cancellation conditions, including the system of 6 equations in 18 variables | an independent check of the erratum of iteration 115 and of iteration 124 that does not depend on my scripts |
| vacuum stability as a relation between inputs | Buttazzo et al., arXiv 1307.3536: stability needs M_h > 129.6 +- 1.5 GeV. A 2024 proceedings (Steudtner, arXiv 2412.09241) puts the combined top mass 172.52(33) GeV at -4.3 sigma from stability, before a 0.5 GeV scheme uncertainty | the only relation between two inputs (m_H, m_t) with a mechanism behind it. It is direction B6 (held, "needs the source") and is missing from the watch list |

### 3.2 Method and statistics

- **The look-elsewhere rule of the probe log was never applied.** The header of `experiments/probes.md` says a p-value after N probes must be read against N. With N = 165 a Bonferroni threshold is 3e-4. Above it survive: F005 (826 bits against a null of 4) and F008's association of pi with epsilon, G and h (Fisher p < 0.0001). Below it: F008's coefficient-companion test with the authors' units (p = 0.0019), F007's scaling beyond units (39 against a null interval of 26 to 35), the H-conic gate (p = 0.036), the operator-dimension ranking (p = 0.002), Koide's look-elsewhere (0.14%). Bonferroni over all rows is too harsh (many rows are not tests of separate hypotheses), but no accounting at all is the other extreme. A table of the gated tests with a false-discovery correction does not exist.
- **Null resolution.** F006 was compared with 15 relabelled copies: the smallest p-value that design can give is 1/16 = 0.06. F007's nulls used 100 redraws: nothing below 0.01 can be claimed. The gates were "above the null maximum" or "above the 97.5th percentile", which hides this.
- **Hit rate of outside readers.** Two external reviews (both 2026-12-07) read iterations 114, 115, 123, the analysis note and the synthesis and found: the neutrality claim too broad; the B - L family not derived with the Higgs couplings; the proton-mass scaling; the missing phase space of neutron decay; a threshold that was a spread between two conventions; a probability of 1e-123 attributed to the wrong measure; the neutral-pion argument; a mislabelled print-out. This review adds three more in documents nobody had read from outside (section 4). [`lessons.md`](lessons.md) already says the ledger cannot see errors that were never found; the hit rate says they exist. The iterations with physics typed from memory and no outside reader are 103 to 106, 112, 116, 118 and 119, and the recent 124, 125 and 127.
- **Pre-registration by one analyst who knows the textbook.** Committing the gate minutes before the run prevents changing it afterwards. It does not prevent choosing tests whose outcome is predictable, which is one candidate for the unexplained fall of the failure share noted in `lessons.md`.
- **The audit checks form, not content.** `scripts/audit_docs.py` checks ids, links and that output files exist. It does not check that a number quoted in the README, the summary and the report is the same number, or that it is the one in the output file. (Example found: `docs/README.md` described the summary as "28 items"; it has 47. Corrected with this review.)
- **Stored outputs of early iterations are snapshots, and one null is not fixed by its seed.** See section 6.

### 3.3 Data currency [memory unless stated]

The particle data are PDG 2024 and CODATA 2022, read at the source on 2026-12-06 [checked in `data/pdg-2024/values.md`]. Results published since that edition and not in the repository: the CMS measurement of the W mass (2024, in agreement with the Standard Model fit, which isolates the CDF value); the final Fermilab muon g-2 result (2025); the first JUNO results on theta_12 and the smaller neutrino splitting (2025); the DESI results on a time-dependent dark energy (2025), which bears on the watch-list row "the cosmological term is a constant". A newer edition of the Review of Particle Physics may exist. None of this changes a finding; the non-closure list of iteration 106 and the watch list should be refreshed from the sources.

## 4. Inconsistencies found in the claims

1. **Lead 33 fails by its own wording.** The lead says "symmetry fixes the structure and not the values" and names as its failure "an allowed term of lowest dimension that is absent". The theta term of QCD is an allowed term of dimension 4 whose coefficient is consistent with zero (below about 1e-10). It lies outside the count of section 3.1 of the analysis (fermion bilinears, no field strengths) but inside the wording of the lead. The correct statement is narrower: every allowed **Yukawa and mass** term is present; among all allowed dimension-4 terms one is absent to ten decades, and that is the strong CP problem, already in the ledger as an input.
2. **The count of inputs assumes Dirac neutrinos.** `src/seed/ledger.py` says so in a docstring; the report, the summary and the formula 2(n^2 + 1) do not. If neutrino masses come from the dimension-5 term, which the watch list treats as the leading case, there are two more phases: 30 and 35, not 28 and 33, and the lepton sector has n(n - 1)/2 more phases than the quark sector.
3. **Iteration 127 lacks its prior art** (section 3.1, first row) and its upper edge is quoted without the published, lower one.
4. **Flavour was closed with masses at mixed scales** (iteration 119 uses the ledger's MS-bar values at their own scales; its report says so). The closure by information (about 7 bits per quark number) does not depend on this, but "no relation among quark masses" was tested on numbers that are not at one scale.

## 5. A computation made for this review: the Z6 quotient [computed, post hoc]

`experiments/2026-12-07-review128/z6_128.py`, reusing the enumeration of iteration 124. A set is called Z6-compatible if, in its primitive normalisation (hypercharges as integers with no common factor, either sign), every multiplet satisfies k = 3 z2 - 2 z3 mod 6 (z2 = 1 for a doublet, z3 the triality), the condition quoted from Tong.

| size | anomaly-free chiral sets | Z6-compatible | with a Higgs mass for every fermion | both |
|---|---|---|---|---|
| 4 | 186 | 0 | 0 | 0 |
| 5 | 4 | 2 | 2 | 2 |
| 6 | 2282 | 2 | 302 | 2 |

The two sets at size 5 are the observed generation and its mirror (3 exchanged with 3bar). The two at size 6 are one set and its mirror: the Standard Model skeleton with a right-handed neutrino, with the hypercharges of the four singlets shifted as (-4, 2, 6, 0) + 6m (-1, 1, 1, -1) at m = 1 (the same set as m = -2; m = 0 and m = -1 contain a sterile singlet and were excluded by the enumeration; larger m leaves the grid). This is the family of the erratum of iteration 115 and of Allanach et al.

Reading: iteration 124 concluded "minimal, not selected" because 151 sets at size 6 share the properties it asked about. **With this one further property the only skeleton left, up to size 6 in this space, is the observed one.** Limits: post hoc and not registered; the condition is restrictive by itself (about four allowed hypercharges per multiplet type on this grid), so few survivors are expected whatever the physics; the space is the one of iteration 124 (hypercharge in sixths up to 2, colour 1, 3, 3bar, SU(2) singlets and doublets); **Known in substance:** a search made after the computation found Hucks, Phys. Rev. D 43, 2709 (1991) (abstract: anomaly cancellation together with the hypercharge quantisation of S(U(3) x U(2)), which is the Z6 quotient, fixes the hypercharge ratios of a family) and a 2025 preprint, arXiv 2512.14839 (search summary: with U(3) x U(2) the minimal fermion content is one generation plus one singlet and the hypercharge is unique). So this is a recomputation, like iteration 124, and what it adds is the count inside that iteration's space and the correction of its reading. Neither paper was read.

## 6. Reproducibility of the stored outputs [computed]

`experiments/2026-12-07-review128/repro128.py` reruns a script and compares its standard output with the stored `output*.txt`. It was run on 40 script and output pairs out of 112 in the repository: the first 16 in folder order (iterations 1 to 17, limit 75 s) and then every pair behind the findings and iterations 101 to 127 (limit 240 s). Table: `output-repro128.txt`.

| outcome | pairs | which |
|---|---|---|
| identical | 26 | among them iterations 47, 101, 105, 106, 113 to 119, 122, 125, 127, the erratum of 115, the analysis after 120 and the synthesis numbers |
| identical in content | 6 | iterations 14, 54, 55, 61 (the stored file also holds the lines of the shell `time` command); 124 (printed run times); 123 (identical to its revision-2 output) |
| stored in two files | 1 | iteration 12 |
| **null not reproducible** | 1 | iteration 99 (F007, F008): the observed values are identical (23 of 57; 39 of 117; chi-square 20.8), but the null changes from run to run although the generator is seeded. Three runs gave exchange-symmetry intervals [5, 15], [5, 14], [6, 14] against the stored [7, 13], scaling intervals with upper end 34 or 35, and p = 0.0017, 0.0018, 0.0019. The gates are met in every run (23 against at most 15; 39 against at most 35). The likely cause is iteration over a Python set, whose order changes between processes [not verified] |
| **differs** | 3 | iterations 10 and 11 (the meter was changed later); `directions/determinacy.py` (the corpus grew: stored "31 of 50", now "102 of 166") |
| no result in time | 3 | iteration 1 controls (150 s), iterations 16 and 104 (75 s); not rerun with a longer limit |

Reading: **every recent result and every finding whose script was rerun gives the same observed numbers today.** Two things do not hold: outputs of early iterations that import the shared package or read the shared corpus are snapshots of the code and data at their commit and cannot be regenerated from the present tree (the commit is not recorded next to the output); and the nulls of iteration 99 are not fixed by their seed, which with 100 draws moves the quoted interval by one or two formulas. 72 pairs were not rerun.

## 7. Where to look, in order

**A. Inside the repository, cheap, able to change a recorded statement**

1. *Prior-art erratum for the "other universes" branch.* (**Done in iteration 129**, see [`iterations/iter-129-report.md`](iterations/iter-129-report.md): the lower edge differs by one input, a weak-decay condition for the deuteron had been missed, and the published upper edges disagree by a factor of two). Read Damour and Donoghue, Agrawal et al., Jaffe et al. and the relevant sections of Adams in full; put the published windows next to ours; state which criterion (deuteron bound, or nuclei bound) each edge uses. Closes when summary items 33, 43, 45 and 46 cite them.
2. *The Z6 property, registered.* Read Hucks (1991) and arXiv 2512.14839 first. Then a larger space than iteration 124 (size 7; one more hypercharge denominator or SU(2) triplets), with the question written before the run: is every Z6-compatible anomaly-free chiral set the observed skeleton? Could move "selected, not merely minimal" (lead 37) from no to yes under a stated condition.
3. *Operator counting against the published series.* Reproduce the counts 2 (dimension 5) and 84 (dimension 6, one generation) with field strengths and derivatives, and restate "bits explained by symmetry" for the whole Lagrangian. This is the description-length measure of the critical review applied where the generators are, and it includes the theta term.
4. *One statistics pass.* A table of every gated test with its p-value, the resolution of its null, and a false-discovery correction; rerun the nulls of F006 and F007 with at least 1,000 draws.
5. *Corpora that others assembled.* The corpora of Constantin et al. (a search today did not find a public release of their data; the paper's data statement must be read) and Wikipedia's list of equations named after people: first reproduce their exponential law with this repository's parser (a check of the instrument against a published number), then run F005, F007 and F008. For F008 specifically, a formulary written in Gaussian units is a natural experiment: iteration 113 found that pi travels with epsilon and h "where units place it", and Gaussian units move the 4 pi from the constant into the field equations. The NRL Plasma Formulary gives its formulas in both systems [memory; its licence was not confirmed today].
6. *An outside reader for the unreviewed physics iterations* (103 to 106, 112, 116, 118, 119, 124, 125, 127). A different model given only the report and the script is enough; both pasted reviews worked that way.

**B. The layer never measured**

7. *Symmetry of equations of motion.* Two routes that need no data: enumerate all scalar partial differential equations of low order and degree and count those invariant under rotations and translations with Galilean or with Lorentz boosts (the analogue of "3 of 45 mass terms"); and a Lie-symmetry finder run on the ODE collections already identified (ODEBench, dysts). This is layer 3 of the critical review of iteration 44 and remains the largest gap between what the project set out to measure and what it measured.
8. *Numbers that are the same in every universe and still unexplained.* Critical exponents depend only on the dimension of space and the symmetry of the order parameter: the one place where the same numbers, not the same formulas, appear in unrelated systems. The two-dimensional values are exact rationals (planted controls supplied by nature); the three-dimensional ones are known to six or seven digits with no closed form [memory]. A calibrated run of the meter on them is a new measurement of the kind F003 is. The same holds for loop coefficients, where zeta values enter: this is where "mysterious" mathematics does occur in physics, in coefficients on rung T0, not in the free inputs. A meter grammar without zeta(3) cannot find the known two-loop coefficient of the electron anomaly, which is a control worth planting.

**C. Watch list, to add**

9. Vacuum stability: m_t and alpha_s (section 3.1, last row). 10. JUNO's precision on the lepton mixing angle. 11. Lattice calculations of nuclei with electromagnetism (already a trigger). 12. A refreshed non-closure list (section 3.3).

**Not worth looking at:** longer formulas, flavour numerology, cosmic coincidences (closed by information); prime hyperspheres and generating operators over the primes (probe 165: no better than random points, and no mechanism).

## 8. Limits of this review

One reviewer, the same analyst who wrote most of the repository, with the same blind spots; an outside review is item 6 for that reason. The literature rows rest on abstract pages and search summaries read today, not on full texts; numbers quoted from them (0.39 to 1.64, 64%, 1.4 to 2.7, 0.90, -4.3 sigma, 31 parameters) must be read at the source before they enter any other page. Section 3.3 is from memory. Section 5 is post hoc. The grading in section 7 is a judgement.
