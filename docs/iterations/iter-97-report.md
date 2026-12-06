# Iteration 97 report (2026-12-06)

Plan: [`iter-97.md`](iter-97.md). No data file was added. Probe 133.

| path | result |
|---|---|
| `raw.githubusercontent.com/SJ001/AI-Feynman/master/units.csv` and `example_data/units.csv` | HTTP 404 |
| `space.mit.edu/home/tegmark/aifeynman/units.csv` | HTTP 404 (an HTML page) |
| repository tree of `SJ001/AI-Feynman` | no units file; only `aifeynman/dimensionalAnalysis.py` |
| `omron-sinicx/srsd-benchmark` tree, `datasets/feynman.py` (3615 lines, 100 equations) | no unit annotation: equations, sampling ranges and constants only |
| GitHub code search for `units.csv` with Feynman equation ids | no result |

Outcome: **no machine-readable per-equation unit source was reachable**, so the dimension assignments of the Feynman and bonus equations remain mine, and F005-F008 have no externally annotated test. The SRSD file does give an independent transcription of the 100 equations (sympy expressions with variable ranges); it could be used to check my parse of the CSV, but not the dimensions, and I did not run that comparison here.

## Status of the leads graph

All nodes were executed on the data that exist: nodes 10, 7, 2, M, F008 on the project corpora; nodes 9, 11, 14 on four sources: the project's own, written sets (iterations 87, 88), Wikipedia equation lists (iterations 91, 94, 95) and Wikipedia Lagrangians (iterations 92, 95). Two items are open for lack of data: an externally unit-annotated equation set (searched in this iteration, not found) and a Lagrangian source in machine-readable form beyond the 3 formulas the rules admit.

```mermaid
graph TD
  I97([iter 97: no external per-equation unit source reachable]) --> D{owner: provide a unit-annotated equation file, or a list of Lagrangians}
  D --> R[F005-F008 with external units; Noether finder on a set I did not select]
```
