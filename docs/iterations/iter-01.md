# Iteration 1: positive controls, split, audit, integers

**Standing permission (owner, 2026-12-06):** all actions allowed; each
iteration starts with a step graph and ends with a graph of the next ones.
Gate thresholds below are **pre-registered**: written before any control was
run, and not edited after.

```mermaid
graph TD
  S0[S0 commit + tag v0.1] --> P1
  S0 --> A1
  P1[P1 Balmer: recover 1/4-1/n^2 from line data] --> PG
  P2[P2 baryons: decuplet spacing + octet GMO] --> PG
  P3[P3 planted laws: recall and false alarm vs noise] --> PG
  P4[P4 Titius-Bode: false pattern, held-out Neptune] --> PG
  S0 --> P2
  S0 --> P3
  S0 --> P4
  PG{P-gate} -- pass --> B0
  PG -- fail --> PX[PX record what the instrument cannot see, restrict earlier verdicts]
  A1[A1 train / held-out split, frozen] --> A3[A3 audit sample of 25 equations]
  A3 --> B0
  B0[B0 integer targets added to the control set] --> B1[B1 shell-filling operator, no target read]
  B1 --> BC{B1 reproduces closures AND beats a lookup baseline?}
  PX --> E
  BC --> E[E iteration report + graph of iteration 2]
  B0 --> F4[F4 analogy engine on non-physics corpora]
  F4 --> E
```

## Pre-registered thresholds

| Gate | Pass condition |
|---|---|
| P1 | the Balmer form `1/4 - 1/n^2` (scale-free) is the best fit at the data precision and p < 0.01 against jittered nulls |
| P2 | *Decuplet:* equal-spacing relation found with p < 0.05. *Octet GMO:* reported either way; failure is labelled **budget-limited** if the evidence budget (bits) is below the bits needed to separate it from chance, not instrument failure |
| P3 | planted-law recall (true shape is the best fit) >= 80% at noise <= 1e-3; detection (p < 0.01) >= 80% at noise <= 1e-3; false alarm rate on random data <= 5% |
| P4 | in-sample fit is reported with its p; the held-out planet (Neptune) prediction error is reported; the instrument "passes" if it does not claim a law that the held-out point refutes, i.e. the held-out error is stated next to the p |
| **P-gate** | P1 and P3 pass; P2 and P4 produce a stated limitation. A failed P1 or P3 restricts the earlier verdicts H4 and H1 to "not supported by an instrument of limited recall" |
| B1 | reproduces the closures 2, 8, 20, 28, 50, 82, 126 without reading them, **and** beats a baseline that looks them up from the single quantum-number rules (i.e. it must reduce to fewer free choices than the closures themselves) |

## Stop rules

A failed P-gate does not stop the iteration: it changes what the verdicts
mean and goes into the report. A failed B1 is written up as a negative.
