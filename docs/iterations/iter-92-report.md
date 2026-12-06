# Iteration 92 report (2026-12-06)

Plan: [`iter-92.md`](iter-92.md). Output: `experiments/2026-12-06-iter92/output-iter92.txt`. Probe 130. Source: Wikipedia (Pendulum (mechanics), Hamiltonian mechanics, Lagrangian mechanics), four Lagrangians transcribed by hand into sympy (selection and transcription mine; the Lagrangians are the pages').

Result: recall 7 of 7 predicted conserved quantities, 0 unexpected; controls 0 of 7 still reported. Targets met. For the two-body case the page's `V(r)` was replaced by a concrete harmonic term (my choice, stated in the plan).

## Reading and limits

- The Noether finder (cyclic coordinates and explicit time independence) works on Lagrangians written by someone else, for the four I selected. The selection favours cases with scalar coordinates; 15 other Lagrangian-like formulas on the same pages (vector forms, field theories, relativistic and electromagnetic couplings, variational problems) were not tested, so the 7 of 7 says nothing about them. Recall on a mechanically parsed set would need a Lagrangian parser I have not built.
- It does not touch lead 9 (symmetry of laws against symmetry of solutions).

## Status of the external-data branch of the leads graph

Node 14 (second source of formulas): executed (iteration 91: 58 equations from Wikipedia lists). Node 9 (Lagrangians): executed on four external Lagrangians (this iteration). Node 11 (tree of limits): the exact-limit instrument was run on the external set too (iteration 91, 2 true relations). Remaining limit: both sources are textbook-family, the parse selects short scalar equations, and the Lagrangian selection is mine.

```mermaid
graph TD
  I92([iter 92: Noether finder 7/7 on Wikipedia Lagrangians]) --> I93[93 consolidation: summary, owner checkpoint, v0.13]
  I93 --> D{what would still change the picture}
  D --> A[a Lagrangian parser with registered selection rules]
  D --> B[an external source with dimensions: a unit-annotated list, e.g. a physics constants and quantities table]
```
