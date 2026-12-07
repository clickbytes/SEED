# Iteration 151 report (2026-12-07): a seed-type rule for the neutrinos in the envelope

Plan: [`iter-151.md`](iter-151.md), committed before the comparison (commit afb9612). Probe 190. Rows E6 and E7 of [`../predictions.md`](../predictions.md).

The two models of Criado and Feruglio (2018) fix the neutrino masses, the lepton mixing angles and the phases from one complex number, the modulus τ, with the charged-lepton Yukawas fixed: the published analogue of the owner's spectral seed (lead 42). Model 1 (Weinberg operator) predicts inverted ordering, Σm = 0.0995 eV, δ = 1.529 π, θ23 in the second octant; model 2 (seesaw) predicts normal ordering, Σm = 0.0759 eV, δ = 1.438 π, θ23 in the first octant, m_ee = 0.0104 eV.

| quantity | model 1 | model 2 | measured (read level: search summaries) | reading |
|---|---|---|---|---|
| sin²θ12 | 0.304 | 0.306 | JUNO 2025: 0.3092 ± 0.0087 | both consistent (−0.6, −0.4 σ on JUNO's error) |
| Σm | 0.0995 eV | 0.0759 eV | DESI 2025: < 0.064 eV (Λ constant), < 0.163 eV (evolving dark energy), 95% | **both excluded if dark energy is constant; both allowed if it evolves** |
| ordering, δ, octant, m_ee | inverted; 1.529 π; second; 0.047 eV | normal; 1.438 π; first; 0.010 eV | not yet decided | open: JUNO, DUNE, Hyper-K, double-beta searches |

## What this says

The envelope now holds a rule of the kind the owner asked about (one parameter, many numbers) for the one sector where this repository had none. Its fate is tied to the dark-energy question: if the cosmological constant is a constant, the DESI bound on the sum of masses excludes both models (and every inverted-ordering spectrum); if dark energy evolves, both stay open. Lead 45 (the neutrino and dark-energy scales) is no longer only a coincidence of scales: the data couple the two.

## Limits

Two models of 2018, the first of their kind; later modular models are not surveyed. Tree-level fits. The cosmological bounds and JUNO numbers are at search-summary level. The δ and θ23 of the models are not compared with the global oscillation fits, which were not read. One reader.
