# Iteration 157 (2026-12-07): the owner's "DNA of the Universe" concept, checked

The owner pasted the summary of a conversation held outside this repository and asked: "this may not be consistent, but try to check it". Probe 196.

How it was checked:
- The parts the literature answers were closed by citation (framework core, step 7).
- The rest was checked against this repository's records.
- No run and no new gate: described, not gated.

Every outside number carries its read level. Report: [`iter-157-report.md`](iter-157-report.md).

## 1. The concept in brief (translated from Polish)

- **A minimal code ("DNA") from which the laws follow:** Λ → F → the rules → an evolving Universe. In the summary, Λ is a hypothetical foundation, not the cosmological constant.
- **Matter as a history:** trajectories in a space of parameters, with the elements as a graph of transformations (nucleosynthesis).
- **An eight-dimensional description of matter:** (Z, N, T, ρ, Y_e, s, B, τ). A second version puts the two invariants of the electromagnetic field, I₁ and I₂, in place of s and B.
- **Electromagnetism as the main organiser of matter across scales,** from quark charges to galactic fields. The summary adds that the strong force and gravity dominate at their own scales.
- **The main hypothesis:** electromagnetism has a multiscale, possibly fractal, mathematical structure. Sine, cosine, parabola, hyperbola, exponential, power law and fractal would be parts of one function, each seen at a different scale. The evidence offered:
  - the Green function of the Helmholtz equation, e^{ikr}/(4πr);
  - the 1/r³, 1/r² and 1/r terms of a dipole's field;
  - the Weierstrass function.
- **A prototype function:** F(x, t, s) = A(s)/x^{p(s)} + B(s) sin(k(s)x − ω(s)t) + C(s)(x − x₀)² + D(s) e^{−λ(s)x} + H(s) W(x), with s a scale parameter.
- **A field resolved by scale,** F̄_μν(x; ℓ), and its derivative in ln ℓ.
- **Dimensionless energy ratios η,** for example magnetic over thermal energy, μ_B B / k_B T.
- **An electromagnetic memory of matter** (remanence, isotopes), with Bayesian reconstruction of the history.
- **Hypotheses H1 to H7** and a research tree R01 to R20. The summary names H2, H4 and H5 as the most promising.

## 2. Verdict

**The main line is consistent, and the summary is honest about its status:** it marks most of its hypotheses as open or speculative, and it says that no new law was found. Checked claim by claim:
1. **Everything it marks as confirmed is known physics.**
2. **The one new physical claim is excluded where it was tested.** H3 says the law of electromagnetism itself has a hidden structure that changes with scale.
   - The exponent in Coulomb's law is 2 to within about 3 × 10⁻¹⁶ in the laboratory.
   - The photon is massless to below 10⁻¹⁸ eV, a test that reaches out to the orbit of Pluto.
   - The only scale dependence of electromagnetism is the known slow running of α, which this repository computed.
3. **The fractals that electromagnetism makes (H1) come from the growth rule, not from electromagnetism.** Viscous fingering, where no field acts, has the same fractal dimension as diffusion-limited aggregation.
4. **The prototype F(x, t, s) predicts nothing as written.** Its free functions of the scale let it fit any curve. This repository's test of shared forms across domains (F004) was negative.
5. **H4 and H5 hold in known physics,** with published reductions to a few parameters.
6. **H6 and H7 are this repository's own question.** Its status: no seed found.

## 3. Claim by claim

| § of the summary | claim | verdict | evidence (read level) |
|---|---|---|---|
| 1, 18 | a minimal generator of the laws | the repository's own question | [`seed-function.md`](../seed-function.md) poses it as an inverse problem with a decoder F and a seed; not found ([review 156](../review-156.md); iterations 155, 156) |
| 2, 3 | matter has a history; the elements form a graph of transformations | known physics | nucleosynthesis in the big bang, in stars, and by the s-, r- and p-processes (memory; decides nothing here) |
| 2 | no separate law for each element | known physics, and in the records | the everyday world depends on five inputs (lead 44; iterations 148, 152); the end of the periodic table near Z = 1/α ≈ 137 is forced (iteration 114) |
| 4 | the eight-dimensional vector | inconsistent as written; repair in §4 below | — |
| 5 | matter, fields and spacetime are coupled through Einstein's equation | known physics, stated correctly | — |
| 7 | electromagnetism organises matter across scales | true from atoms to materials; the strong force dominates in nuclei and gravity on large scales, as the summary itself says | iteration 152: the electromagnetic phenomena form one shape group, set by α and m_e |
| 8, H3 | the law of electromagnetism has a multiscale or fractal structure | **excluded where tested** | Coulomb's law as 1/r^(2+q): "q = (2.7 ± 3.1) × 10⁻¹⁶" (Williams, Faller and Hill 1971, Phys. Rev. Lett. 26, 721; agent's reading of the abstract). Photon mass < 1 × 10⁻¹⁸ eV, from the magnetohydrodynamics of the solar wind out to Pluto's orbit (Particle Data Group 2026, Ryutov 2007; agent's reading of pdgLive). The electron magnetic moment tests quantum electrodynamics at "1 part in 10¹²" (Fan et al. 2023, Phys. Rev. Lett. 130, 071801; abstract). α runs only logarithmically: computed in the README, 1/127.931 at 91 GeV against 1/127.930 ± 0.008 |
| 9.1, 9.2 | the Green function mixes cos, sin and 1/r; a dipole's field has 1/r³, 1/r² and 1/r terms | true and textbook. These are pieces of one solution of one linear wave equation with a point source, seen at different distances. They are not parts of a hidden function | F005: laws share pieces, and every piece is known physics |
| 9.3 | the Weierstrass function | a mathematical example only, as the summary says; no physical role is shown | — |
| 10 | the prototype F(x, t, s) | no content as written. A, p, B, k, ω, C, x₀, D, λ and H are free functions of s, and W adds two more parameters, so it fits any curve. By the bit rule its cost exceeds any gain unless the dependence on s is fixed in advance | F004 (shared forms across domains: no more than the null); [`seed-framework.md`](../seed-framework.md), condition 1 |
| 11 | a field resolved by scale, and its derivative in ln ℓ | known: averaging gives the macroscopic Maxwell equations, and the renormalisation group does the rest. For quantum electrodynamics this derivative is the running of α | — |
| 12 | dimensionless energy ratios η | known: these are the standard dimensionless groups (plasma beta, magnetisation, the coupling parameter). The repository has the tool (`seed.cli pi`, Buckingham–Pi) | worked example in §5 |
| 13, H4 | matter keeps traces of its history | true in specific systems (isotope ratios, remanent magnetisation); a single particle keeps none, as the summary says | memory; decides nothing here |
| H1 | electromagnetism makes fractal structures | true, but the fractal comes from Laplacian growth, not from electromagnetism | dielectric breakdown "naturally leads to fractal structures" (Niemeyer, Pietronero and Wiesmann 1984, Phys. Rev. Lett. 52, 1033; abstract). Viscous fingering, where no field acts: "D = 1.62 ± 0.04 consistent with D for diffusion-limited aggregation clusters" (Måløy, Feder and Jøssang 1985, Phys. Rev. Lett. 55, 2688; abstract) |
| H2 | a common scaling function for the electromagnetic organisation of matter | where such a function exists (growth patterns, turbulence), it is shared with systems without fields, so it is not a property of electromagnetism | as H1 |
| H5 | many parameters reduce to a few | true where it has been computed. In nuclear statistical equilibrium the composition "minimizes the free energy" at a given temperature and density for "the prescribed electron fraction" (Seitenzahl et al. 2008, arXiv 0808.2033; abstract). The reading that three numbers fix it is ours. The r-process is restricted by "the entropy, the electron fraction, and the dynamic time scale" (Hoffman, Woosley and Qian 1997, Astrophys. J. 482, 951; abstract) | also lead 44 |
| H6, H7 | a common grammar; a minimal generator | the SEED question | not found |

## 4. Inconsistencies, and how to repair them

1. **The eight-dimensional vector mixes two kinds of quantity.**
   - (Z, N) describe one nucleus; (T, ρ, Y_e, s, B) describe the medium around it.
   - For one nucleus, Y_e = Z/(Z + N) is not a new coordinate.
   - For a medium, the state is a composition (the abundance of every (Z, N)) together with T, ρ, Y_e and the fields. The entropy s follows from these through the equation of state.
   - τ is the parameter along a history, not a coordinate of the state.

   **Repaired form:** the state is the abundances X(Z, N) together with (T, ρ, Y_e) and the fields (E, B); a history is a path through these states. In equilibrium three numbers fix the composition. Out of equilibrium, the r-process needs three conditions of the path (§3, H5).
2. **One letter has three meanings.**
   - Λ is the summary's hypothetical foundation.
   - Λ_cos is the cosmological constant.
   - λ in this repository is the Higgs quartic, the owner's earlier candidate seed.

   This page calls the summary's Λ "the generator".
3. **"Fractal electromagnetism" confuses the law with its solutions.** Maxwell's equations in vacuum are linear and have no length scale of their own. Scale enters only through sources, media and boundaries, and through the logarithmic running of α. When a dipole's field changes from 1/r³ near the source to 1/r far away, that is one solution seen at different distances, not a change of law.
4. **§17 of the summary marks fractal magnetic structures as confirmed.** That is correct, but the cause is the growth rule (H1 above).

## 5. Worked example for §12: when a magnetic field reorganises an atom

The magnetic energy of an electron, μ_B B, equals the binding energy of hydrogen (one rydberg) at

B₀ = ħ / (e a₀²) = α² m_e² c² / (e ħ) = 2.35 × 10⁵ T

This is the atomic unit of magnetic flux density, `data/qudt/VOCAB_QUDT-CONSTANTS.ttl`, 2.350517 × 10⁵ T. It is fixed by α and m_e alone, two of the core five inputs (lead 44).
- Laboratory magnets reach about 10² T (memory), more than a thousand times below B₀. In the laboratory, magnetic fields only perturb atoms.
- Only the fields of white dwarfs and neutron stars reach B₀ or exceed it (memory).
- So the variable B of the eight-dimensional vector matters for atomic structure only in compact stars.

This is the kind of η that is useful: it names the scale where one regime gives way to the next, and that scale comes from the core constants.

## 6. What this changes in the plan

- **No new lead.** The parts that bear on the seed are already lead 44 (few inputs) and the SEED question itself (H6, H7). F004 is closed.
- **One closed node in the plan graph:** a scale-dependent law of electromagnetism (H3), excluded where tested.
- **A testable form of H5 for matter, if the owner wants it:** how many bits does a nuclear mass formula with a few parameters save on the roughly 3,000 measured nuclear masses, and how many of its parameters follow from the core five? The Coulomb term follows from α and the nuclear radius. It would be a new node of the plan, not run here. Its answer is expected to be known physics.

## 7. Limits

- **One reader.** Most sources were read as abstracts by an agent; the Particle Data Group value was read from pdgLive.
- **Not verified, so not used:** Armstrong, Rickett and Spangler 1995 (the "great power law in the sky" of interstellar turbulence). The fetch failed.
- **Items marked "memory" decide no verdict.**
- **What the H3 exclusion covers:** deviations of the inverse-square law, or a photon mass, over the scales tested, from atoms to the size of the solar system. It does not exclude a structure outside those scales, or one that leaves every one of these observables unchanged. The latter would have no observable consequence.
