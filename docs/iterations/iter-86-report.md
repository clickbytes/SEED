# Iteration 86 report (2026-12-06): synthesis of the leads graph

The graph asked for in the goal is executed as far as the current data go:

| node | outcome |
|---|---|
| 10 parity and time reversal | T-parity is (time + current exponent) mod 2: adds nothing beyond units (iteration 83) |
| 7 which pi vanish with hbar | 11 of 14 formulas lose every pi; the 3 that keep one are geometric or normalisation (iteration 84) |
| 2 minimal number of dimensions | 87% of formulas need at most M, L, T; current (44% of SI formulas) and temperature (15%) are the extras (iteration 85) |
| description M | units + cycles + geometry + normalisation account for most numbers: F008 |
| 1 and 6 geometric coefficients, two kinds of pi | partial support, not a test: sphere (4 pi) and circle (2 pi) both present; geometric pi and cycle pi are separate classes with different companions (F008) |
| F008 | written, with caveats |
| 9, 11, 14 Lagrangians and the second independent source | not executed: needs data from outside (see `docs/leads.md`) |

Also: the sentence in the iteration 85 report that gave a wrong count was replaced by the correct one (104 of 120 formulas in ranks 0 to 3).

```mermaid
graph TD
  I86([iter 86, v0.11, F008]) --> D{owner: external data}
  D -- second source of formulas --> R[repeat F005-F008 with the same nulls]
  D -- Lagrangians or field equations --> N[Noether finder on external data, lead 9]
  I86 --> X[lead 1: coefficients for line and plane sources need formulas of other dimension: not in the corpora]
  R --> E[what survives a second source]
  N --> E
  X --> E
```
