# The sealed envelope: what the living leads predict

Written 2026-12-07 (iteration 147, [plan](iterations/iter-147.md), [report](iterations/iter-147-report.md)). The commit that adds this file is the seal: a row may be added later, never changed. When a measurement arrives, its outcome goes in a new line under the row, with the source.

Why this file exists: a relation fitted to numbers already known can always be found (that is what the nulls of this project measure). A relation that names a number before it is measured cannot be tuned to it. This is the only kind of evidence for a seed that an outside reader cannot discount as a search.

| id | lead | prediction | now measured | what decides it | kills it |
|---|---|---|---|---|---|
| E1 | 43: λ(M_Pl) = 0 (iterations 140, 146) | **top pole mass 170.97 ± 0.48 GeV** (matching 0.11, α_s 0.36, M_h 0.05, non-perturbative 0.3) | 172.57 ± 0.29 (Monte Carlo mass), 172.4 ± 0.7 (pole from the cross-section); T = 2.12, 1.68 | a threshold scan of top pairs at an electron-positron collider (pole mass to about 0.1 GeV); a better α_s narrows the prediction | a pole mass beyond 5 σ of the combined budget |
| E2 | 43, the same condition read for α_s | **α_s(M_Z) = 0.1220** at M_t 172.57; **0.1216** at M_t 172.4 | 0.1180 ± 0.0009 (4.5 and 4.0 σ on the α_s error alone; the full budget gives the T of E1) | lattice and collider determinations of α_s | not independent of E1: the two fall together |
| E3 | 31: the lepton triple of Koide (Koide 1981; iteration 119, post hoc) | **m_τ = 1776.969 MeV** (error from m_e and m_μ below 0.0001 MeV) | 1776.93 ± 0.09 MeV (−0.43 σ) | τ-pair threshold scans (BESIII, a future τ-charm factory) at a few hundredths of an MeV | a measured m_τ more than 5 σ from 1776.969 with an error near 0.02 MeV. The relation holds for pole masses only; running masses miss it widely |
| E4 | none | **no living lead says anything** about the neutrino mass ordering, the sum of neutrino masses or the leptonic CP phase | ordering open; sum bounded by cosmology; CP phase weakly constrained | JUNO, DUNE, Hyper-K, cosmological surveys | — |

## What the envelope says about the programme

Two of the three rows rest on one condition (E1 and E2 are one test). E3 is prior art from 1981, not a result of this project. Row E4 is empty: the next large measurements in particle physics (neutrinos) will not test any seed candidate of this repository, because none makes a claim about them. A seed that does should be written here before those results arrive.

## Notes added later (the rows above are not changed)

- 2026-12-07, review 149: for E1, the LHC has seen an excess at the top-pair threshold consistent with toponium (CMS 2025, ATLAS 2025 at 7.7 sigma, CMS single-lepton channel); no collaboration has extracted a top mass from it yet, but the threshold is a route to the pole mass that may come before an electron-positron collider. For E4, JUNO's first 59 days (November 2025) give sin²θ12 = 0.3092 ± 0.0087 and Δm²21 = (7.50 ± 0.12) × 10⁻⁵ eV², no ordering yet. Published predictions for E4 exist outside this repository (modular flavour symmetry); see `review-149.md`. Read from search summaries.

## Rows added later

| id | lead | prediction | now measured | what decides it | kills it |
|---|---|---|---|---|---|
| E5 | outside, the source of lead 43: asymptotic safety of gravity (Shaposhnikov and Wetterich, arXiv 0912.0208, December 2009), added 2026-12-07 | Higgs mass 126.3 + 4.1 (m_t − 171.2)/2.1 − 1.5 (α_s − 0.1176)/0.002 GeV ± 2.2 (their eq. 12): 126.5 at m_t 171.3 | 125.20 ± 0.11 (from 2012) | — | — |
| E6 | outside, a seed-type rule for the leptons: modular flavour symmetry, one modulus τ (Criado and Feruglio 2018, arXiv 1807.01125, model 1, Weinberg operator), added 2026-12-07 | **inverted ordering**; masses 0.0490, 0.0498, 0.00075 eV (Σm = 0.0995 eV); m_ee = 0.0473 eV; δ = 1.529 π; sin²θ23 = 0.577 (second octant); sin²θ12 = 0.304 | see the outcome lines | JUNO and DUNE (ordering), Hyper-K and DUNE (δ, octant), double-beta searches (m_ee), cosmology (Σm) | normal ordering established; Σm below 0.099 eV established |
| E7 | outside, the same paper, model 2 (seesaw, τ = −0.2005 + 1.0578 i), added 2026-12-07 | **normal ordering**; masses 0.0109, 0.0139, 0.0511 eV (Σm = 0.0759 eV); m_ee = 0.0104 eV; δ = 1.438 π; sin²θ23 = 0.459 (first octant); sin²θ12 = 0.306 | see the outcome lines | as E6 | inverted ordering established; θ23 in the second octant established; Σm below 0.076 eV established |
| E8 | outside, one modulus τ for the neutrinos **and the matter-antimatter asymmetry** (Okada, Shimizu, Tanimoto and Yoshida 2021, arXiv 2105.14292, A4 modular model with leptogenesis; lead 46), added 2026-12-07 | **normal ordering**; δ_CP in **[5°, 40°] or [320°, 355°]** where the observed baryon asymmetry is reproduced (at most of the observed order); Σm 66 to 84 meV there (60 to 84 in all); m_ee 0.003 to 3 meV; lightest heavy neutrino 1.5e13 to 6.5e13 GeV | see the outcome lines | JUNO and DUNE (ordering), DUNE and Hyper-K (δ), cosmology (Σm) | inverted ordering established; δ_CP established outside both windows; Σm below 0.066 eV established |

- E5 outcome (iteration 150): as written, 0.59 σ from the measured Higgs mass: **came true**, written two and a half years before the discovery. At today's top mass the same condition gives 128.5 ± 1.6 GeV (T 1.7 to 2.1): it now stands or falls with E1.
- E6 and E7 at entry (iteration 151): sin²θ12 against JUNO 0.3092 ± 0.0087: −0.6 and −0.4 σ, consistent. Σm against DESI 2025: both are above the bound with a cosmological constant (0.064 eV at 95%), so both are **excluded if dark energy is a constant**; both are below the bound with evolving dark energy (0.163 eV). The neutrino rule therefore depends on the dark-energy question (lead 45). Ordering, δ, octant and m_ee are open. The rows of the envelope's own leads are unchanged: E4 still holds for this repository.
- E8 at entry (iteration 153): Σm 66 to 84 meV is above DESI's bound with a cosmological constant (64 meV): **excluded if dark energy is a constant**, allowed if it evolves (163 meV), as E6 and E7. The same holds for most normal-ordering spectra with a lightest mass above about 0.01 eV, since oscillations alone require at least about 59 meV; this is a general tension of the bound, not a mark of these rules. δ, ordering and m_ee are open. The first rule in the envelope that ties the neutrinos to the amount of matter in the universe.
