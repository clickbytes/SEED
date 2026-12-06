# Iteration 91 report (2026-12-06)

> **ERRATUM (iteration 94).** The equation loader of this iteration read the symbols `E` and `I` as Euler's number and the imaginary unit (sympy's default), so equations containing them were mis-parsed. After the fix (all identifiers become positive symbols) the set holds **66 equations** and the registered tests give: **A** 5 links against a relabelling-null maximum of 5: gate **not met**; **B** 0 pi nodes: untestable; **C** 52 of 66 against null 42.4 replaced by 48.3 [44, 53]: gate **not met** (52 is below the 97.5th percentile 53). The "gates met" statements below are therefore **superseded**; the original output is kept as `output-iter91-before-fix.txt`, the corrected one as `output-iter91.txt`. The unchanged parts: the source, the extraction rules, and the two true relations behind A (damped to undamped oscillator; canonical momentum to `m v`).

Plan: [`iter-91.md`](iter-91.md). Output: `experiments/2026-12-06-iter91/output-iter91.txt`. Probe 129. Source: eight English Wikipedia "List of equations" pages (`data/wikipedia/`, CC BY-SA), parsed mechanically; **58 equations** survive the registered filters (553 `<math>` elements; 394 with exactly one `=`; 211 to 235 dropped by the skip rules; 119 parsed; 58 after the last filter). Not written by the project. Not independent of the textbook family (Wikipedia lists Halliday- and Feynman-type equations), and the parse selects short scalar formulas. Dimensions unavailable, so only dimension-free tests ran.

| test | result | gate |
|---|---|---|
| A, exact limit links (F006) | 5 links; relabelling null [0,0,0,2,2,1,0,2,0,0,0,2,0,0,1], max 2 | above the null max: **met** (5 > 2) |
| B, pi census (F008) | **1 pi node** in 58 equations (Gaussian normalisation `1/(2 sqrt(pi L ...))`); permutation test impossible (n = 0) | **not testable** |
| C, power law in some variable (F007) | 48 of 58; null mean 42.4, 95% [39, 46] | above the 97.5th percentile: **met** (48 > 46) |

## Reading of A, with the judgement that counts

The 5 links come from only two physical relations: the damped oscillator frequency reduces to the undamped one (`b -> 0`, true), and the canonical momentum `p = A q + m v` reduces to `m v` when the field or charge goes to zero (`A -> 0`, `q -> 0`, true, 3 links) plus one coincidence of names (`m -> 0` and `v -> 0` give `A q`, which matches the photon momentum line). The count 5 against a null max 2 therefore rests on two true relations plus counting multiplicities; as a gate it is met, as evidence it is weaker than F006's 4 links in 120 formulas and for the same reason (few equations).

## What this does for the findings

- **F007 (power laws):** replicates on a source not written by the project (48 of 58 against null 42.4 [39, 46]); the margin is small, like in the other two sets. Exchange symmetry and scaling beyond units were not run (they need dimensions).
- **F006:** two true relations found in an external set, none contradicting; too few equations to say more.
- **F008:** **untested**: the Wikipedia lists contain few formulas with pi after the parse filters (1 pi node). The reason is the filter, not nature: equations with `\pi` often carry vector or multi-letter notation and were dropped. Nothing about F008 changes.
- **F005 (shared pieces):** not run: the 58 equations are too few and the names are the source's own.

## Failures and limits recorded

First extraction attempts produced mangled symbols (letters of `\omega` multiplied); the final run keeps the mechanical filters in `extract91.py` and does not hand-edit any equation. A first run crashed on a regex with an unescaped backslash, fixed; no result changed. Wikipedia thermodynamics page was a redirect and is not used.

## Next

```mermaid
graph TD
  I91([iter 91: external set of 58: F007 replicates, F006 two true relations, F008 untestable]) --> I92[92 widen the external set: relax the parse filters by rule (allow text-labelled subscripts mapped to single symbols), re-run A and C and B; registered before]
  I92 --> I93[93 external Lagrangians: Wikipedia Lagrangian pages and the Euler-Lagrange examples, parse and run the Noether finder]
```
