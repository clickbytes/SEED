# Iteration 11 report (2026-12-06)

Plan: [`iter-11.md`](iter-11.md). Outputs: `experiments/2026-12-06-iter11/output-iter11.txt`, `output-iter11-x1.txt`, and `experiments/2026-12-06-iter10/output-iter10-corrected.txt`. Probes 053-055.

## Erratum to iteration 10 (found by the 11X1 smoke check)

The `match_integer` option added in iteration 10 used the criterion "target within 5% of an integer". Every target above about 20 satisfies that, so for large targets the null was built from near-integers and the p-values were pushed too high (the opposite error to the one it was meant to fix). A second copy of the old null block also survived the first patch. Both are fixed (`NEAR_INTEGER = 0.02`, absolute). Effect on the iteration-10 numbers (corrected output in `output-iter10-corrected.txt`):

| | iter 10 as merged | corrected |
|---|---|---|
| 10W1 precise ratios, nominal hits (p < 0.05) | 2 of 22 | **3 of 22** (electron-proton 0.038, triton moment 0.027, neutron-electron moment 0.021) |
| 10W3 pairwise forms, nominal hits | 0 of 28 | **2 of 28** (m_mu/m_e x mu_n/mu_N 0.032; (mu_p/mu_N)^2 = 7.799996 ~ 6 + 9/5, p = 0.003) |
| formulas within 3 sigma | 0 | 0 (unchanged) |
| near-integer artefacts (deuteron-proton, helion-, triton-proton) | removed | removed |

The conclusion survives (no formula within 3 sigma of any target), but the statement "0 of 28" in the iteration-10 report was wrong and is superseded by this table. The (mu_p/mu_N)^2 case shows a second null defect: targets near a *simple fraction* (7.8 = 39/5), not only near an integer, look significant. It is 800 sigma off the data, so the sigma rule rejects it; a fraction-matched null is queued.

## 11X1: recall of planted four-leaf formulas (corrected meter)

| u | detection | planted value among 5 closest | false alarms |
|---|---:|---:|---:|
| 1e-4 | 10% | 55% | 5% |
| 1e-6 | 55% | 100% | 5% |
| 1e-8 | 95% | 100% | 5% |
| 1e-10 | 95% | 100% | 5% |

So the iteration-9/10 negatives (precisions 1e-8 to 1e-11 for most nucleon and lepton ratios) are informative: a planted 4-leaf formula would have been flagged 95% of the time. For ratios measured at 1e-7 or worse (muon ratios 2.2e-8 are borderline, the neutron moment at 2.3e-7 and the tau ratios at 7e-5 are not) the negative carries little weight.

## 11X5: Koide relation with sigmas

Q = (m_e + m_mu + m_tau) / (sqrt m_e + sqrt m_mu + sqrt m_tau)^2 = 0.66666056 +- 6.6e-6 against 2/3: **-0.92 sigma**. The m_tau predicted from Q = 2/3 and the electron and muon masses is 1776.969 MeV; CODATA-derived 1776.861 (difference -0.92 sigma, the same number since Q and m_tau carry the same information). **Pass.** Among the relations tested in this project (meter searches, baryon sum rules, formulas for CODATA ratios) it is the only simple one that matches its data within uncertainty. Caveats, all recorded in `docs/verdicts.md` and not removed by this result: the relation was found by search in 1981 (so its look-elsewhere factor is unknown and cannot be computed by the meter, whose grammar does not generate it), only one relation fits at 1e-5 precision, and the tau mass uncertainty (6.8e-5) is what allows it to hold. The historical claim that it predicted the later-measured tau mass is from memory and not verified here.

## Next

```mermaid
graph TD
  I11([iter 11 done]) --> Y1[12Y1 fraction-matched null: near simple rationals, rerun probes 050-052 and 054]
  I11 --> Y2[12Y2 Koide look-elsewhere: enumerate relations of the Koide family (sums of powers over powers of sums) on random mass triples with the same precision]
  I11 --> Y3[12Y3 charged leptons only versus quarks: does Koide-type Q hold for quark triples with sourced masses]
  I11 --> Y4[12Y4 conclusions document and decisions for the owner]
  Y2 --> G{random triples give Q within 1e-5 of a simple fraction more than 1 in 100?}
  Y3 --> R12[iteration 12 report, PR]
  Y1 --> R12
  G --> R12
  Y4 --> R12
```
