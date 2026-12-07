# Iteration 148 plan (2026-12-07): every candidate number by field and by energy scale; is there a trend?

Owner's request of 2026-12-07: "collect every possible candidate to test from every field of physics, with the scale at which it operates; maybe there is a trend." Committed before the counts are made. Probe 188. The request opens a catalogue against the stopping rule of `report.md` section 6; it is bookkeeping on records that exist (iterations 116, 118, 123) and on one published table, so no statistic is read and no finding can come out of it. If a trend shows, it becomes a lead with a test to register later, never a result of this step.

## Sources (nothing typed from memory except where marked)

- **The inputs**: the 33 free numbers of iterations 116 and 118 (28 of the Standard Model with gravity, 5 cosmological), with their smallness in decades (iteration 118).
- **Who feels which input**: the 22 by 32 exponent matrix of iteration 123 (revision 2, `experiments/2026-12-07-iter123/output-scale123-rev2.txt`), threshold |exponent| > 0.1 as registered there.
- **Fields above the nucleus**: Tegmark, Aguirre, Rees and Wilczek 2006 (astro-ph/0511774), tables 1 and 2 (read on 2026-12-07 through the arXiv HTML v3, cross-checked with ar5iv): the masses of galaxies, stars, planets, asteroids and people as powers of α, β = m_e/m_p and m_p in Planck units (order-of-magnitude, as they say).

## Fields and their energies (fixed now; one energy per field, the typical energy of the quantities the field itself studies)

| field | energy (eV) | observables of iteration 123 | inputs added by definition (felt by the field's own measurements, not in the list of 123) |
|---|---|---|---|
| electroweak and top | 1e11 | 15 Higgs mass, 16 W mass | y_t (top mass) |
| flavour and τ (heavy mesons, τ decays, the neutron dipole) | 2e9 | 22 τ rate | CKM s12, s23, s13, δ; y_s, y_c, y_b; θ_QCD |
| hadrons and muon | 3e8 | 8 proton mass, 9 pion mass, 21 muon rate | none |
| nuclear | 1e6 | 10 n − p, 11 electron capture, 12 neutron decay, 13 helium fraction | none |
| stars | 1e3 | 14 Chandrasekhar mass | none |
| atoms and chemistry | 1e1 | 1 hydrogen binding, 2 Bohr radius, 3 fine structure, 5 molecular vibration, 7 Dirac limit, 20 m_e/m_p | none |
| molecules and hyperfine | 1e-3 to 1e-5 (plotted at 1e-4) | 4 hyperfine, 6 molecular rotation | none |
| neutrinos | 5e-2 | none | m_ν, Δm²21, Δm²31, PMNS s12², s23², s13², δ |
| cosmology | 2.3e-3 (ρ_Λ^1/4) | 17 vacuum energy / m_p⁴, 18 dark / baryonic, 19 fluctuation amplitude | τ (reionisation), n_s |
| Planck scale | 1.22e28 | none | none (G sets the unit; lead 43 ties λ and y_t there through the running, which is not a measurement) |

Count for each field: the number of distinct inputs that matter (union over its observables plus the added ones).

## What is reported (described, not gated)

1. The catalogue of the 33 inputs: field, own energy scale (mass of the particle or the scale of the process), smallness (iteration 118), the lowest-energy field that feels it, and the published relations proposed for it (from this repository's records only).
2. The count per field against its energy, as a table and one figure (`docs/figures/candidates-by-scale.svg`).
3. The table of Tegmark et al. for the fields above the nucleus.
4. A list of the trends that show, each with the prior art that already states it, or marked as new.

## Limits known before

The energies are a choice (fields overlap: cosmology spans from 1e-33 eV to MeV, neutrino masses are meV but are measured at MeV to GeV). The counts depend on the list of observables of iteration 123, on the units (the vacuum energy in proton units brings in the proton's inputs) and on the threshold 0.1. The additions by definition are judgement. Nothing here can show a trend beyond chance; it can only show where one might be looked for.
