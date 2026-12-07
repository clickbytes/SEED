# Timeline: what was done, in which order, and what came of it

Written in iteration 108 (2026-12-07) from the iteration plans, reports, changelog and the negatives table. The whole record spans 107 iterations between 2026-12-06 15:58 and 2026-12-07 00:25 (about 8.5 hours of wall clock; the iterations are small). Numbers for each iteration are in [`iterations/`](iterations/), the searches in [`../experiments/probes.md`](../experiments/probes.md), what failed in [`negatives.md`](negatives.md).

| phase | iterations | question | what came of it |
|---|---|---|---|
| 1. Controls and numerology | 1-14 | Can the instruments recover known things (integers, Koide, atomic filling), and is there a short formula for the CODATA ratios? | Filling operators work when the level order is given; numerology on ratios negative up to 4 leaves; the near-integer null criterion had a flaw (found in iteration 11, corrected). Koide's relation is the one survivor, with no theory. |
| 2. Description length and censuses | 15-29 | Is description length a better ranking? What numbers are left in laws? Does the analogy engine mean anything? | MDL ranking helps short laws only; leftover numbers are 1, small fractions, or pi from geometry; the count of cross-domain forms is the same after shuffling domain labels (a null that removed the apparent result). |
| 3. Moseley thread | 30-41 | Does a relativistic term fix the exponent of Moseley's law? | Improves extrapolation 3 to 20 times but misses its registered accuracy; thread closed until a primary table exists. Several registered gates failed here. |
| 4. Critical review, independent corpus | 42-46 | Is the project asking the right question? | The review said the project studied strings of solved formulas with too many directions. The 100 Feynman equations as an independent corpus **withdrew F001** (unit-fixed share 26%, below its vocabulary null). |
| 5. Shared sub-structure | 47-57 | Do independent formulas share pieces beyond chance? | F005: a dictionary of 11 pieces saves 9.3%; narrowed in 53 (no transfer by name to other books), partly restored in 55 (shape-level pieces transfer). Units pay for little in bits (56). |
| 6. Limits between theories | 58-63 | Can limits among formulas be found mechanically? | F006: recall 20 of 21 planted; 3 relations in 120 independent formulas against 0 in the null; sparse. |
| 7. Symmetries and pi | 64-86 | Do symmetries and geometry explain the leftover structure? | F007 (exchange, scaling beyond units, weak but above strong nulls); Noether finders work on hand-written Lagrangians; F008 (pi is sphere, cycle or normalisation). Several registered gates failed (75, 76, 78) and one design flaw was recorded (78). |
| 8. External data | 87-102 | Do F005 to F008 survive on sources I did not write? | A parser bug (erratum, iteration 91) reversed the first external result; on 66 Wikipedia equations F006 and F007 were **not confirmed**; the Lagrangian parser admitted 3 of 19 formulas. The authors' own units file was found in iteration 98 and F007 and F008 held with it (99); F001's withdrawal held (101). No second independent unit-annotated set exists in the places searched (97, 102). |
| 9. Constants and compute | 103-107 | Do constants follow from one another, and does the shape of pi encode space? | Constants map with closure (103), running of alpha and the failed unification in the Standard Model (104), pi as a fingerprint of three dimensions (105), 28 independent inputs (106), a CUDA meter that extends the F003 negative to 5 and 6 leaves (107). |
| 10. Retrospective | 108-111 | What in the history made results better? | Two rules, one open question: outside information ends long-lived errors, the failure share fell without a tested reason; see [`lessons.md`](lessons.md). |
| 11. Dependency graph and synthesis | 112 to 121, the synthesis and analysis notes | How many dependency structures are possible, is the direction of arrows physical, where might a root be missing? | About 10^139 DAGs on 28 nodes; seed choice not unique (45 of 55 atomic pairs); hubs are bookkeeping; analytic map in [`synthesis.md`](synthesis.md) with six candidate tests. |

## Turning points

- **Iteration 11:** the near-integer null criterion was wrong for every target above 20 (relative 5% rather than absolute). First recorded correction by a control.
- **Iteration 24:** the shuffled-domain null erased the headline of the analogy engine.
- **Iteration 44 and 46:** the vocabulary null, then the independent corpus, withdrew the 61% unit-fixed share (F001).
- **Iteration 53:** the 20 bonus formulas showed that the shared pieces do not transfer by name.
- **Iteration 91:** a parser bug (`E` and `I` read as constants) produced a favourable external result that was retracted after the fix.
- **Iteration 98:** the owner said he did not know where the units file was; the search found it, and the dimension objection to F007 and F008 was answered.
- **Iteration 138:** textbook dynamical systems (ODEBench) are not more symmetric than random placements of their variables; two instrument fixes before the recorded run, disclosed.
- **Iteration 136:** the Z6 quotient selects the observed fermion content only in the smaller spaces; with SU(2) triplets a set of one generation's size with exotic charges passes too (gate not met; lead 40 narrowed).
- **Iteration 135:** which equations of motion symmetry allows: Klein-Gordon under Lorentz, nothing with a time derivative for a real scalar under Galilean boosts, Schrodinger once the field carries a phase.
- **Iteration 134:** the Higgs is unusually close to criticality at the Planck scale (p = 0.0012 and 0.00025 under two priors); lead 41; top pole mass 170.8 GeV on the watch list.
- **Iteration 133:** F005 and F006 on the CC0 corpora of Constantin et al.; F006 replicated weakly (generalisations), F005 not gated.
- **Iteration 132:** the exact number of operators symmetry allows (Hilbert series); lead 33 made exact; one reading of the plan withdrawn.
- **Iteration 130:** larger nulls for F006 to F008 (p = 0.001 to 0.002); one table of 21 gated tests with corrections; F005 rows are bounds set by 100-draw nulls.
- **Iteration 129:** the published Higgs-vev windows read and set next to iteration 127; its upper edge corrected (weak decay of the deuteron); Geng and Marshak read in full.
- **Iteration 128:** review of the whole project: omissions in the literature and in the statistics, two claims narrowed, a post hoc lead on the Z6 quotient.
- **Iteration 127:** the seed as a one-parameter slice (hydrogen and deuteron conditions along the Higgs-vev line and four others); post hoc count of integer constants.
- **Iteration 126:** report of the whole project, audit extension for experiment paths, stopping rule, tag v0.25.
- **Iteration 125:** a map of the conditions for hydrogen and deuterium from two published models (figure 3 of Borsányi et al. read by eye; a 2026 lattice-plus-EFT deuteron threshold read at the source); the value 1.65 of iteration 123 is not supported by the figure.
- **Iteration 124:** the anomaly-free chiral sets of one family counted again (known work): the observed generation is minimal, not selected; 151 sets at size 6 share its properties.
- **Iteration 123 and an erratum:** the scale sensitivity table (decoupling holds in part: 14 of 32 inputs silent, gates not met); an external review corrected iterations 114 and 115 (the Higgs couplings were part of the argument that fixes the charges, and neutron charge is not fixed once a right-handed neutrino is allowed).
- **Iteration 122:** the replication on QUDT definitions, with power fixed before the run: shared pieces transfer (mostly the ratio shape), exact limit links do not (0 against 5.1 expected), the symmetry tests stayed under their power threshold.
- **Analysis note and iteration 121:** every direction graded ([`analysis-120.md`](analysis-120.md)): symmetry fixes which terms exist (3 of 45) and none of their sizes; the inputs hold 263 bits, too few for any longer formula; the old replication had power 0.20; a second independent source (QUDT, 371 equations) is feasible.
- **Iteration 118:** the two numbers with the largest smallness are the two of positive mass dimension, and the third largest (gravity's weakness) is produced by a coupling of order 1/50; **iteration 119:** the lepton Koide relation survives a look-elsewhere over all nine masses, and nothing else does; **iteration 120:** four routes searched, no second independent source.
- **Iteration 115:** consistency fixes the charges given the number of colours but not the number of colours; **iteration 116:** the free-input count rose from 28 to 33 once cosmology was included; **iteration 117:** the first formula-level support for the compact-versus-non-compact idea, marginal and confounded.
- **Iteration 112:** the owner's graph idea became a measured object: the number of possible graphs, the non-uniqueness of the seed, and the finding that hubs disappear when definitions are removed.
- **Iteration 107:** compute (a GPU) changed what a negative result covers, without changing the physics.

## Counts (as of iteration 123)

174 probe rows; 8 findings (F001 withdrawn, F002 uninformative, F003 to F008; F006 not replicated); 109 tests; 53 items in [`summary.md`](summary.md); tags v0.1 to v0.25.
