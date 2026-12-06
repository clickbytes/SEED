# Iteration 29 report (2026-12-06)

Documentation pass, no new experiment: `summary.md` brought up to iteration 29 (items 7-9 added, counts refreshed), `owner-checkpoint.md` refreshed, `CHANGELOG.md` section v0.3 added. Tag `v0.3` after merge.

## Graph of the next iterations (for the owner)

```mermaid
graph TD
  NOW([state after iteration 29, v0.3]) --> D1{owner decides 1-3}
  D1 -- stop at formula level, keep tools --> T1[tidy and release the toolkit: name change, docs, package]
  D1 -- continue the operator line --> O1[30 operator corpus D11 pilot with a failing baseline]
  D1 -- more data first --> S1[30 primary sources: NIST X-ray and ionisation tables, PDG quark masses at one scale]
  S1 --> S2[31 rerun Moseley profile and quark Koide with sourced data]
  O1 --> O2[31 level order from hydrogenic plus screening: predict Z 55..103 signs with f electrons]
  O2 --> O3[32 molecules and solids: bond order and band filling]
  T1 --> R[public release decision]
  S2 --> D2{anything survives}
  O3 --> D2
  D2 -- yes --> C[confirm mode on new data, then write up]
  D2 -- no --> T1
```
