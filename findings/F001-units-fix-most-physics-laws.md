# F001: ~~units fix most physics laws~~ (withdrawn 2026-12-06, iteration 46)

> **Withdrawn as stated.** On an independent corpus (the 100 Feynman equations, `iterations/iter-46-report.md`) the unit-fixed share is 26%, below a vocabulary null of 40% (95% interval 31-50%) and below it at every number of quantities where the null is nonzero (n = 3 to 6). The 61% below reflects the short, curated laws of this repository's own corpus. What remains: the share depends on law length and vocabulary, and textbook laws are less unit-fixed than random combinations of quantities. The original text is kept for the record.

**Status:** finding, **narrowed on 2026-12-06 (iteration 44)**: the share is a property of the vocabulary of physical quantities, not of the laws (see "Narrowing" below). Sources: probe 014, iteration 1, iteration 43 (`experiments/2026-12-06-iter43/output-iter43.txt`).

## Statement

In the 166-equation physics corpus, 102 laws (61%) have exactly one dimensionless group (Buckingham k = 1): their form is fixed by their units up to one pure number. In the 31-equation chemistry, biology and economics corpus the share is 6 of 31 (19%). One-sided hypergeometric p = 1.4e-05.

## Controls it survived

| check | result |
|---|---|
| frozen train / held-out split (iteration 3, never tuned on) | train 72/113 = 64%, held-out 30/53 = 57% |
| definitions and identities removed | physics 79/132 = 60%; other 6/27 = 22% |
| stratified by number of quantities in the law | physics higher in every stratum with data (3 quantities: 57/73 vs 2/8; 4 quantities: 34/57 vs 2/15) |

## Mechanism

Both corpora use the same number of quantities per law (mean 3.75 against 3.81), but outside physics the quantities share dimensions more often (mean dimension rank 2.26 against 1.61; biology 0.67): concentrations, counts, populations and money are dimensionless or share one unit, so units constrain less. The gap is a property of how many independent dimensions a field's quantities carry.

## Narrowing (iteration 44, probes 089-090)

Random sets of symbols drawn from the physics corpus's own vocabulary, with the same sizes as the laws, have exactly one dimensionless group 60.2% of the time (among sets that admit any group); real laws 61.4%. So laws are not more unit-fixed than arbitrary consistent combinations of physical quantities. What stands: (a) the difference between fields is a difference between their vocabularies of quantities; (b) outside physics real laws are less unit-fixed than their vocabulary gives (19% against 40%); (c) dimensional constants are not the cause (share unchanged with constants set to 1). The headline "units fix most physics laws" remains true as a description and carries no information about laws beyond the vocabulary.

## Caveats

- Both corpora were written by the analysing author; selection is the main threat. The non-physics corpus is small (31 laws; chemistry 13, biology 9, economics 9).
- Dimensional analysis is a century old (Buckingham 1914, Bridgman 1922); the content here is the measured share on these corpora, not the idea.
- The result depends on the dimension system: treating "amount" or "currency" as base dimensions is a choice.

## What would withdraw it

The 61% / 19% gap shrinking below a factor of 2 on an equation list assembled independently of this repository.

## Check with the authors' units (iteration 101)

With dimensions from `units.csv` instead of mine, the Feynman unit-fixed share is 26.0% against a vocabulary null of 47.6% [38.5, 57.1] (22.5% vs 44.4% with the bonus formulas). The withdrawal does not depend on my dimension assignments.
