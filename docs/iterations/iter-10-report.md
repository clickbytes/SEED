# Iteration 10 report (2026-12-06)

> **Erratum (iteration 11):** the near-integer criterion used here fired for every target above ~20 and a duplicate of the old null block remained. Corrected counts: 3 of 22 and 2 of 28 nominal hits, still 0 within 3 sigma. See [iter-11-report.md](iter-11-report.md). The qualitative conclusion stands; the numbers below marked v2 are superseded.

Plan: [`iter-10.md`](iter-10.md). Output: `experiments/2026-12-06-iter10/output-iter10.txt`. Probes 051-052.

| Node | Result |
|---|---|
| 10W1 meter v2 on the 22 precise ratios | with the near-integer matched null the deuteron-proton ratio goes from p = 0.004 to 1.0, the triton moment from 0.027 to 0.95, alpha-proton from 0.106 to 1.0; two targets stay below 0.05 (electron-proton mass ratio 0.031; neutron-electron moment 0.021), compatible with the ~1 expected among 22 (P(>= 2) = 0.30). **No formula is within 3 sigma of any target** |
| 10W3 pairwise relations | 28 products, quotients and squares of six precise independent constants: 0 with corrected p < 0.05, 0 within 3 sigma |

Prediction written before the run (near-integer hits lose significance; no relation within 3 sigma): **confirmed on both counts**.

## Reading

- The false positives of iteration 9 were an artefact of the null, as suspected; the meter v2 removes them. The honest residue is two nominal hits at p ~ 0.02-0.03 among 22 tests, with formulas 1e1 to 1e6 sigma away from the data. That is a number the meter would report on pure noise.
- No simple product or quotient of the proton/electron/muon/neutron masses, magnetic moments and alpha reproduces a four-leaf formula either. If a closed-form relation between these constants existed with at most four symbols from {1..9, pi, e}, the meter would very likely have found it (probe 048 measured recall 100% at 1e-6 for planted *3-leaf* formulas; recall for planted 4-leaf formulas was not measured and is queued as 11X1).
- Scope of the negative: the grammar (4 leaves, five operators, constants 1..9, pi, e), the dimensionless CODATA ratios of nucleons and leptons, and pairwise products. It says nothing about longer formulas (5+ leaves, which at this precision need more than 20 bits of budget each), or about quantities with larger uncertainty (quark masses, mixing angles, the cosmological constant).

## Next

```mermaid
graph TD
  I10([iter 10 done]) --> X1[11X1 recall curve at 5 leaves: how much precision is needed and is the search tractable]
  I10 --> X2[11X2 the 1e-5 to 1e-2 precision band: Bayesian budget instead of search, which constants fall in it]
  I10 --> X3[11X3 write the project's honest conclusion document: what the toolkit says, what it cannot say]
  I10 --> X4[11X4 pause check for the owner: three decisions pending in verdicts.md]
  X1 --> R11[iteration 11 report, PR]
  X2 --> R11
  X3 --> R11
  X4 --> R11
```
