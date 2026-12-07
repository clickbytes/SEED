# Iteration 147 plan (2026-12-07): the sealed envelope (predictions of the living leads for quantities not yet measured well)

Follows iteration 146. Committed before the run. Probe 187. This is a record, not a search: no new relation is proposed, and no relation is chosen after seeing a value. Every row is a lead that already survived a registered test, written down with the measurement that would kill it.

## Rows (fixed now)

- **E1, lead 43 (λ(M_Pl) = 0)**: the top pole mass, 170.97 ± 0.48 GeV (iteration 146). No new computation.
- **E2, lead 43 in another coordinate**: the α_s(M_Z) for which λ(M_Pl) = 0 holds at the measured top mass, for definitions A (172.57) and C (172.4), with the instrument of iteration 146 (bisection in α_s, other inputs as there). Reported with the distance to the world average 0.1180 ± 0.0009 in units of its error. Described only: it is the same test as E1, not a second one.
- **E3, lead 31 (the lepton triple of Koide)**: the τ mass from Q = (m_e + m_μ + m_τ)/(√m_e + √m_μ + √m_τ)² = 2/3 with the PDG 2024 pole masses of e and μ (`data/pdg-2024/values.md`), the root of the quadratic in √m_τ that lies above √m_μ. Error from m_e and m_μ propagated. Distance to the measured 1776.93 ± 0.09 MeV in units of the measured error. Prior art: Koide 1981; not blind (lead 31 survived post hoc).
- **E4, neutrinos**: for each living lead, does it say anything about the neutrino mass ordering, the sum of neutrino masses or the CP phase? Expected answer: none does; the row records it.

## Gates

- **K-G0 (instrument)**: E3 at the PDG values gives m_τ within 0.1 MeV of 1776.97 MeV, the value quoted for the Koide relation in the literature (from memory; marked as such).
- **E-G0 (instrument)**: E2 reproduces the critical top mass of iteration 146 when its α_s is put back in (within 0.05 GeV).
- No reading gate: the envelope states predictions and kill conditions; the verdicts come from future measurements.

## Limits

Not blind for E1 to E3 (all three relations were known to sit near the data). E2 is a re-expression of E1. One analyst.
