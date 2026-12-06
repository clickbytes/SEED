# F001: units fix most physics laws, far fewer outside physics

**Status:** finding (2026-12-06). Sources: probe 014, iteration 1, iteration 43 (`experiments/2026-12-06-iter43/output-iter43.txt`).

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

## Caveats

- Both corpora were written by the analysing author; selection is the main threat. The non-physics corpus is small (31 laws; chemistry 13, biology 9, economics 9).
- Dimensional analysis is a century old (Buckingham 1914, Bridgman 1922); the content here is the measured share on these corpora, not the idea.
- The result depends on the dimension system: treating "amount" or "currency" as base dimensions is a choice.

## What would withdraw it

The 61% / 19% gap shrinking below a factor of 2 on an equation list assembled independently of this repository.
