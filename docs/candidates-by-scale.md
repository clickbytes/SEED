# Every candidate number, by field and by energy scale

Iteration 148 ([plan](iterations/iter-148.md), [report](iterations/iter-148-report.md)), at the owner's request: "collect every possible candidate to test from every field of physics, with the scale at which it operates; maybe there is a trend." Bookkeeping on records that exist (iterations 116, 118, 123) and on one published table. Nothing here is a finding; it shows where a test could be registered.

![How many of the 32 free inputs each field of physics feels](figures/candidates-by-scale.svg)

## 1. The fields and what they feel

| field | typical energy | inputs that matter | which |
|---|---|---:|---|
| Planck scale | 1.2e28 eV | 0 | none measured (G sets the unit; lead 43 ties λ and y_t there through the running) |
| *(gap)* | 200 GeV to 1.2e19 GeV | — | no measured physics for 17 decades |
| electroweak and top | 1e11 eV | 5 | α, sin²θ_W, y_t, m_H/v, v/M_Pl |
| flavour and τ | 2e9 eV | 11 | y_e, m_τ/m_e, y_s, y_c, y_b, the four CKM numbers, θ_QCD, v/M_Pl |
| hadrons and muon | 3e8 eV | 8 | α, y_e, sin²θ_W, α_s, m_μ/m_e, y_u, y_d, v/M_Pl |
| nuclear | 1e6 eV | 11 | α, y_e, sin²θ_W, α_s, y_u, y_d, y_s, y_c, y_b, CKM s12, v/M_Pl |
| stars | 1e3 eV | 6 | α, sin²θ_W, α_s, y_c, y_b, v/M_Pl |
| atoms and chemistry | 1e1 eV | 5 | α, y_e, sin²θ_W, α_s, v/M_Pl |
| neutrinos | 5e-2 eV | 7 | the lightest mass, two mass differences, four PMNS numbers |
| cosmology | 2.3e-3 eV | 14 (6 own) | ρ_Λ, Ω_b, Ω_c, τ, A_s, n_s; the other 8 enter only because the vacuum energy is counted in proton units |
| molecules and hyperfine | 1e-4 eV | 5 | α, y_e, sin²θ_W, α_s, v/M_Pl |

Every one of the 32 inputs is felt by at least one field. sin²θ_W and α_s appear in atoms only through the proton mass (an effect of the basis in which iteration 123 wrote the inputs, see its limits).

## 2. Trends that show

| trend | what the numbers say | already stated in |
|---|---|---|
| **A shared core of five.** | α, y_e, sin²θ_W, α_s and v/M_Pl are felt by 5 to 8 fields each; **21 of the 32 inputs are felt by one field only** (the neutrino seven, the cosmological six, y_t, m_H/v, three CKM numbers, θ_QCD, m_μ/m_e, m_τ/m_e). Everything from molecules to stars runs on the core, plus the light quark masses for nuclei. | Tegmark et al. 2006, table 2 (atoms, stars, planets, galaxies as powers of α, β = m_e/m_p and m_p in Planck units); decoupling of heavy physics (Appelquist and Carazzone 1975, from memory) |
| **Not monotonic in energy.** | The count does not grow with energy. It peaks at the nuclear scale (11) and in flavour (11). In nuclear physics the reason is cancellation: the neutron-proton difference is a small difference of large terms, so its exponents are large in every input it touches (iteration 123). Flavour counts are high by definition (the CKM numbers are measured there). | the anthropic window of the light quark masses and the Higgs vev (Agrawal, Barr, Donoghue and Seckel 1997; Damour and Donoghue 2008; in `prior-art.md`) |
| **The desert.** | No field between about 200 GeV and the Planck scale: 17 of the 34 decades have no measured physics. | the hierarchy problem; lead 30 (iteration 118: the two numbers with mass dimension are the two most extreme) |
| **Macroscopic objects are powers of one large number.** | In Planck units the mass of a star is about m_p⁻² and of a galaxy about α⁵ β^(−1/2) m_p⁻³; m_p itself (10^-19 in Planck units) comes from α_s at high energy by dimensional transmutation (iteration 118 part C: α_s⁻¹ ≈ 52 at the Planck scale gives 10^-38 for (m_p/M_Pl)²). | Tegmark et al. 2006 table 2 (order-of-magnitude, as they say); Carr and Rees 1979 (from memory, not read) |

## 3. Candidates for a registered test (none run here)

The shared core is where a seed would pay the most: one relation for one of these five numbers would be felt by every field below the nucleus. What is known about each:

| core input | relation proposed in the literature or in this repository | status here |
|---|---|---|
| α | no accepted relation; numerology on α is closed (F003, the stopping rule) | not to be reopened without a new mechanism |
| α_s | sets m_p/M_Pl by transmutation; a value at the Planck scale near 1/52 | physics, not a seed; reopens only with a reason for 1/52 |
| sin²θ_W | 3/8 at the unification scale in simple-group unification | the Standard Model couplings do not meet (iterations 143, 145); would need new particles |
| y_e | the lepton triple of Koide (with m_μ, m_τ) | lives; sealed prediction E3 in [`predictions.md`](predictions.md) |
| v/M_Pl | the hierarchy problem; lead 43 ties λ, not v, to the Planck scale | open; no relation in this repository predicts v |

The specialists (21 inputs felt by one field each) can only be tested in their own field: the neutrino seven by oscillation and cosmology, the cosmological six by the sky. Row E4 of the envelope records that no lead says anything about the neutrino seven.

## 4. Limits

The energies are a choice, and fields overlap. The counts depend on the 22 observables of iteration 123, on the units, and on the threshold 0.1. The inputs added by definition are judgement. The two trends that look most like structure (the shared core and the macroscopic powers) are both stated in the literature; neither is new here.
