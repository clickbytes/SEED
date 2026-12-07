# Iteration 121 plan (2026-12-07): candidate second sources named from knowledge of the field, feasibility only

Iterations 97, 102 and 120 searched dataset indexes (GitHub, the Hugging Face index, the web, Wikidata) and found no second independent source. This iteration names candidates that are not datasets of equations by title (a units ontology, a commercial knowledge base, an open textbook, collections of dynamical systems, model files of particle physics) and checks only whether each could serve. **No test of a finding is run here.** This plan is committed before any candidate is looked at.

## Candidates, written before looking

1. **QUDT** quantity-kind vocabulary (units ontology; I recall a LaTeX definition and a dimension vector per quantity kind).
2. **Wolfram Language `FormulaData`** (I recall named physical formulas with a physical quantity per variable).
3. **OpenStax University Physics**, the "Key Equations" list at the end of each chapter (openly licensed textbook).
4. **Collections of dynamical systems as equations**: ODEBench and `dysts` (for the equation-of-motion layer, which `critical-review.md` names as the largest omission).
5. **FeynRules / UFO model files** (Lagrangians of particle-physics models written by others).

## Acceptance rules

- **Rule U (units), unchanged from iterations 102 and 120:** laws of physics as formulas written by people other than this project, not the Feynman set or a reworking of it, readable mechanically, no selection of items by me, at least 50 equations with a unit or dimension for at least 90% of their symbols.
- **Rule P (power), new, from `experiments/2026-12-07-analysis120/power.py`, computed before this plan:** a source is *adequate* for a test only at the size that gives 80% power at the first source's effect size: 33 formulas for exchange symmetry, 136 for scaling beyond units, 246 for the power-law share, about 93 formulas holding 38 pi nodes for the pi census, 48 to 237 formulas for limit links depending on the null maximum. A source that meets rule U but not rule P for a test is accepted for the tests it is adequate for and no others.
- **Rule F (formula-level, no units), new, written now:** for the tests that need no dimensions (shape-level transfer of shared pieces, exact limit links, exchange symmetry, power-law share): at least 246 equations parsed mechanically from a source written by others, not Feynman-derived, chosen by a rule that names no equation (for example "every entry of every Key Equations list").
- **Rule L (Lagrangians), unchanged:** at least 20 Lagrangians with coordinates and velocities readable by the Noether finder. For equations of motion that are not Lagrangians (candidate 4) there is no instrument yet; the candidate is assessed only for what instrument it would need.

## What is measured

Per candidate: whether it exists as recalled, its licence and access, the count of items, the count that carry a formula, the share of symbols that can be given a dimension mechanically, and which rule it meets. Counts come from the source itself where it can be downloaded without an account; otherwise from its documentation, labelled as such.

## Reading rule

Each candidate is recorded as: meets rule U and P for named tests; meets rule F; meets rule L; needs a decision by the owner (account, licence); or negative. A candidate recalled wrongly (it does not exist or lacks what I recalled) is recorded as such.

## Limits written now

Candidates come from my memory of the field, so the list is a second convenience sample; feasibility is not replication; a source can meet a rule on counts and still fail when parsed (iteration 91: a parser error, iteration 94: sparse unit tables); the definitions in a units ontology are definitions of quantities, a different population from the laws of a textbook, and a result on them would have to be read with that difference stated.
