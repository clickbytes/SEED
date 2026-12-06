# Iteration 16 report (2026-12-06)

> **Erratum (iteration 21):** the statement below that s and p are degenerate is retracted. A profile of the fit shows a sharp minimum near p = 2.06-2.07, s = 0.3-0.4; the textbook pair (1, 2) is 23.6 times the rounding noise of the data. See [iter-21-report.md](iter-21-report.md).

Plan: [`iter-16.md`](iter-16.md). Outputs: `experiments/2026-12-06-iter16/output-iter16.txt`, `output-iter16-p2.txt`, `output-smoke.txt`. Probes 062-063.

## 16C1: a free shift, E = A (Z - s)^p

| Data | s | p | rms | gate |
|---|---:|---:|---:|---|
| Moseley K-alpha (recalled values) | 0.31 | 2.07 | 0.02% | **fail** (registered: s in [0.5, 1.5], p in [1.8, 2.2]) |
| Moseley with p fixed at 2 | 0.93 | 2 (fixed) | 0.25% | for reference |
| Kepler (period against a) | 0.000 | 1.500 | 0.06% | **pass** (s within 0.1 of 0, p within 0.05 of 1.5) |

- **The free-shift family describes the Moseley data better than anything in the leaf grammar** (0.02% against 0.19% for the best 5-leaf interpolant and 1.03% for (Z-1)^2), with three parameters.
- **The registered gate failed because s and p are degenerate.** With p free the best fit has s = 0.31, p = 2.07; with p fixed at 2 the shift is 0.93, i.e. the textbook screening constant of about 1. The same data support both; the pair (s, p) is not separately determined by them, and a bootstrap on the grid returned intervals narrower than the grid step (0.01), which is not an informative uncertainty and is not used. I record the gate as failed rather than reinterpret it.
- **Kepler is recovered by the shifted family with s = 0 and p = 3/2 exactly on the grid**, consistent with the leaf-grammar result; the family does not hallucinate a shift where none exists.
- Combined with iteration 14-15: for exact laws the leaf grammar and MDL pick the textbook form; for an approximate law (Moseley) any family flexible enough to fit the data picks parameters that differ from the textbook values in ways that the data cannot separate. The textbook "(Z - 1)^2" is an approximation with a stated precision of about 1%, not something the search should be expected to return.

## 16C2: do the experiment scripts still run?

All 20 scripts that existed at the start were run through `seed experiments run`, each in a fresh process (`experiments/2026-12-06-iter16/smoke_all.py`, output in `output-smoke.txt`). **18 exit 0; 2 exited 1** (`directions/composite_parameters`, `directions/constant_patterns`): both require the CODATA file path as an argument and printed their usage. The CLI now supplies the default path to scripts that mention `allascii.txt`; both then run with exit 0 (checked by hand, not re-run through the smoke script). The longest scripts are iter1-controls (287 s), iter5 (134 s), iter2 (100 s). That the scripts run is not that their outputs equal the committed ones: random seeds are fixed, so they should, but no byte comparison was made.

## Next

```mermaid
graph TD
  I16([iter 16 done]) --> D1[17D1 documentation audit: README, roadmap, verdicts agree with probes 001-063]
  I16 --> D2[17D2 source the Moseley energies and quark masses from primary tables if reachable; else leave flagged]
  I16 --> D3[17D3 new road: scaling relations (allometry-style) in the physics corpus: exponent vs dimensional exponent]
  I16 --> D4[17D4 pause: owner checkpoint review if the owner answered]
  D1 --> R17[iteration 17 report, PR]
  D2 --> R17
  D3 --> R17
  D4 --> R17
```
