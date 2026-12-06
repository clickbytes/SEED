# Iteration 42 report (2026-12-06)

Documentation closure of the Moseley thread (iterations 30-41): owner checkpoint and CHANGELOG (v0.6) updated; no new experiment. Open item: a primary-source line table.

```mermaid
graph TD
  I42([iter 42, v0.6]) --> D{owner decisions 1-3}
  D -- formulas only --> T[tidy and release the tools]
  D -- operators --> O[operator corpus D11 with a failing baseline]
  D -- data first --> S[primary tables: X-ray lines, PDG quark masses at one scale, NIST ionisation Z > 86]
  S --> R[rerun Moseley, quark Koide, ionisation rule with sourced data]
```
