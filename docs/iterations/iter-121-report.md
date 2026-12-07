# Iteration 121 report (2026-12-07): candidate second sources, feasibility (one positive)

Plan: [`iter-121.md`](iter-121.md), committed before any candidate was looked at (commit c08110f). Probe and output: `experiments/2026-12-07-iter121/qudt121.py`, `output-qudt121.txt`; data snapshot `data/qudt/`. Probe 154. **No finding was tested in this iteration.**

## Result per candidate

| candidate | exists as recalled | access and licence | counts | rule met |
|---|---|---|---|---|
| **QUDT** quantity-kind vocabulary | yes | public file, CC BY 4.0 | 1,242 quantity kinds, **all with a dimension vector**; 376 with a LaTeX definition; **371 hold an equation**; 353 carry a gloss of the form "where x is ..."; 718 glossed symbols, 62% mapped to a quantity kind by name alone; **144 equations with every glossed symbol mapped**; 215 of the 371 are free of calculus, vector and phasor notation (a proxy for what the parser reads), 99 of those fully mapped; 6 equations contain pi (3 of the plain ones) | **rule U met** (99 to 144 against 50); rule F borderline (215 plain equations against 246); adequacy by rule P below |
| Wolfram Language `FormulaData` | yes, by its documentation: properties `QuantityVariableDimensions` and `QuantityVariablePhysicalQuantities` give a dimension per variable | needs the Wolfram Engine or a cloud account; `wolframscript` is not on this machine | number of formulas not stated in the documentation found | **owner's decision** (account, licence) |
| OpenStax University Physics, Key Equations | yes: a Key Equations page per chapter, three volumes | text under CC BY; **the page carries a statement that the book may not be ingested into large language models or generative AI offerings without the publisher's permission** (as reported by the search summary of the Volume 3 page) | not fetched | **not used**; would need the publisher's permission (owner's decision) |
| ODEBench and `dysts` | yes: 63 ordinary differential equations of dimension 1 to 4 (ODEBench); 131 to 135 chaotic systems (`dysts`) | public repositories | equations of motion as text or code; no units, no Lagrangians; model systems from several sciences, not laws | rule L not met; **no instrument exists** (a finder of symmetries of a vector field would be needed) |
| FeynRules model database | yes: model files with Lagrangians, grouped as extensions of the Standard Model, supersymmetric, extra-dimensional, effective theories | public wiki, Mathematica syntax | number of models not established | rule L not met (field theories, not coordinates and velocities); **no instrument exists** |

## QUDT against rule P (size needed for 80% power at the first source's effect)

| test | needs | QUDT offers | adequate |
|---|---|---|---|
| exchange symmetry (F007) | 33 formulas with units | 99 to 144 | yes |
| shape-level transfer of shared pieces (F005) | 10 formulas, no units | 215 | yes |
| limit links (F006) | 48, 128 or 237 formulas for a null maximum of 0, 2 or 5; no units | 215 | depends on the null the source produces |
| power-law share (F007) | 246 formulas, no units | 215 | borderline, below |
| scaling beyond units (F007) | 136 formulas with units | 99 to 144 | only if the mapping of constants raises the count |
| pi census (F008) | 93 formulas holding 38 pi nodes | 3 to 6 equations with pi | no |

## Reading

- **The second independent source exists.** It was not found by iterations 97, 102 and 120 because it is not a dataset of equations by title: it is a units ontology whose quantity kinds were defined, following ISO 80000, by a formula in terms of other quantities. It is written by others, is not derived from the Feynman set, is chosen by a rule that names no equation (every quantity kind with a LaTeX definition holding an equation), and gives a dimension for every defined quantity and, through the gloss, for most symbols.
- **It is a different population.** These are definitions of quantities (median two glossed symbols), not the laws of a textbook. A replication on them tests whether F005 to F007 are properties of how physics writes relations between quantities in general; a failure could come from the population and not from the finding. The plan of the replication has to say so before the run.
- **The unmapped glosses are mostly constants** (electric constant, elementary charge, Boltzmann constant, magnetic constant, reduced Planck constant), which QUDT keeps in a separate vocabulary with their own dimension vectors, so the 62% mapping can be raised mechanically.
- **F008 cannot be replicated there** (too few equations with pi), and no source found so far can replicate it.
- Two candidates need a decision that is the owner's (Wolfram: account and licence; OpenStax: permission), and two need instruments that do not exist.

## Not done

No formula was parsed into an expression; the counts of "plain" equations come from a notation proxy, and iteration 91 showed that a parser can fail where counts looked sufficient. The replication is the next iteration, with its own plan.

## Limits

Candidates came from my memory of the field; the gloss match covers the symbols the definition describes, and symbols left undescribed are not counted; the proxy for parseable equations looks at the first formula of each definition; the OpenStax restriction is quoted from a search summary and was not read on the page itself, because the page was not fetched.

## Sources

QUDT: https://github.com/qudt/qudt-public-repo (file `src/main/rdf/vocab/quantitykinds/VOCAB_QUDT-QUANTITY-KINDS-ALL.ttl`). Wolfram: https://reference.wolfram.com/language/ref/FormulaData.html. OpenStax: https://openstax.org/books/university-physics-volume-3/pages/11-key-equations. ODEBench: arXiv:2310.05573. dysts: arXiv:2110.05266. FeynRules: https://cp3.irmp.ucl.ac.be/projects/feynrules/wiki/ModelDatabaseMainPage.
