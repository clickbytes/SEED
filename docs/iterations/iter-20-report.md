# Iteration 20 report (2026-12-06)

Plan: [`iter-20.md`](iter-20.md). Output: `experiments/2026-12-06-iter20/output-iter20.txt`. Probe 067.

| | laws | containing pi |
|---|---:|---:|
| with epsilon_0 or mu_0 | 11 | 4 (36%) |
| all other FIXED laws | 91 | 15 (16%) |

Prediction (at least twice as often with the SI electric constants): **confirmed** (2.3x). But the convention explains a minority: **15 of the 19 pi-containing laws have no epsilon_0 or mu_0**; their pi comes from geometry (period of a pendulum, Kepler's third law, spherical flux, Jeans length, free-fall time, thermal wavelength, Fermi energy, geometric cross-section, and so on). The correction is applied to the iteration-19 report, which had guessed otherwise.

## Release

`docs/CHANGELOG.md` summarises iterations 1-20 and the repository is tagged `v0.2`.

## Next (iterations 21 onwards, for the owner or a next session)

```mermaid
graph TD
  I20([iter 20 done, v0.2]) --> H1[21H1 sourced primary data: PDG quark masses at one scale, NIST X-ray and ionisation tables, replace flagged copies]
  I20 --> H2[22H2 same-scale quark Koide test, pre-registered tolerance]
  I20 --> H3[23H3 operator corpus (D11): Maxwell, Poisson, Noether as operators with predictions that can fail]
  I20 --> H4[24H4 free-shift grammar in the law search with parameter identifiability check]
  I20 --> H5[25H5 level order from hydrogenic + screening: predict ionisation sign changes for Z = 55..86 including f electrons]
  H1 --> H2
  H5 --> D{owner decision on continuing}
  H3 --> D
  H4 --> D
  H2 --> D
```
