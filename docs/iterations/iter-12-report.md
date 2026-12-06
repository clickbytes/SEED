# Iteration 12 report (2026-12-06)

Plan: [`iter-12.md`](iter-12.md). Output: `experiments/2026-12-06-iter12/output-iter12.txt`, `output-iter12-y2b.txt`. Probes 056-057.

| Node | Result |
|---|---|
| 12Y1 fraction-matched null | 47 targets (22 precise ratios + 25 distinct pairwise forms): nominal hits (p < 0.05): plain 6, integer-matched 5, fraction-matched **3**, expected by chance about 2.4. The 39/5 artefact (mu_p/mu_N)^2 = 7.799996 goes from p = 0.003 to 0.76. **Prediction confirmed.** The three remaining nominal hits (electron-proton mass ratio 0.038, triton moment 0.027, neutron-electron moment 0.021) are all 10 to 1e6 sigma off their best formulas |
| 12Y2 Koide look-elsewhere | for 200,000 random hierarchical lepton-like triples, the share with at least one member of a six-member Koide family within a tolerance of a fraction p/q (q <= 9): **0.19%** at the observed deviation (9.2e-6), **0.58%** at a 3-sigma tolerance (3.0e-5, fixed by the measurement). The registered prediction (0.2% to 5%) is slightly violated at the lower bound for 9.2e-6 and confirmed for 3 sigma |

## Reading

- **Meter v3 (integer- and fraction-matched nulls) leaves 3 nominal hits among 47 targets, in line with chance, none consistent with its data.** The numerology direction on dimensionless CODATA ratios is closed within the 4-leaf grammar, with recall for planted 4-leaf formulas of 95% at precision <= 1e-8 (probe 053).
- **Koide stays unexplained but is no longer a mystery of probability.** A chance coincidence of this quality within the family I enumerated has probability about 0.2% to 0.6% per triple. That is small enough to be interesting and large enough to be a plausible fluke given decades of looking at lepton masses by many people (the human look-elsewhere factor is not in the number). The family and the tolerance were chosen knowing the answer, so this is a *bound on how special Koide could be*, not a test. The only clean test would be a new triple: the same relation for quarks (needs sourced running masses) or for a fourth-generation lepton (not available).
- Direction for the quark check: the relation is scheme-dependent for quarks (running masses), so a quark Koide test needs a stated scale, which the ledger currently does not carry.

## Next

```mermaid
graph TD
  I12([iter 12 done]) --> Z1[13Z1 source quark masses and scale with uncertainties: PDG tables, MSbar at 2 GeV and at M_Z]
  I12 --> Z2[13Z2 Koide-family test on quark triples with sourced masses: pre-register fractions and tolerance]
  I12 --> Z3[13Z3 conclusions page: what the toolkit can and cannot say, three decisions for the owner]
  I12 --> Z4[13Z4 clean-up: single entry point `seed experiments`, rerun all experiment scripts from the CLI]
  Z1 --> Z2
  Z2 --> G{any triple within 3 sigma of a simple fraction}
  Z3 --> R13[iteration 13 report, PR]
  Z4 --> R13
  G --> R13
```
