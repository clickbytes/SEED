# Review 154 (2026-12-07): what the search for a seed missed, a second and more careful pass

The owner asked, after iterations 150 to 153: "analyse everything much more carefully and tell me if we missed something". [Review 149](review-149.md) branched the framework into seven directions; this pass checks the records against five lists instead. (1) The ten seed families of [`seed-function.md`](seed-function.md), one by one. (2) The 32 inputs: which ones a known mechanism could make outputs. (3) Rules from outside this repository whose predictions came true, the strongest evidence class of [`seed-framework.md`](seed-framework.md). (4) Disagreements between measurements of our own inputs. (5) Known failed predictions of the same numbers (prior art for the negatives).

Read level: search summaries unless a paper is named with a section; "memory" marks what was not looked up in this pass. Nothing here is a test.

## 1. The largest omission: inflation

The repository counted the amplitude A_s and the tilt n_s of the primordial fluctuations as two free inputs (iteration 116) and never targeted them. Two rules make them outputs, and both have a prediction that came true.

- **R² gravity** (Starobinsky 1980; Mukhanov and Chibisov 1981). One parameter, fixed by A_s. It predicts a red tilt n_s = 1 − 2/N and r = 12/N² (N = 50 to 60): n_s 0.960 to 0.967. Written in 1981; the tilt was measured below 1 at high significance only by Planck (2013); Planck 2018 gives 0.9649 ± 0.0042.
- **Higgs inflation** (Bezrukov and Shaposhnikov 2007, arXiv 0710.3755; with Magnin, 2008, arXiv 0812.4950). The Higgs boson is the inflaton. One new parameter ξ, fixed by A_s; n_s = 0.97 and r = 0.0034. This is SEED-09 ("one scalar field") in its strongest published form, and it touches lead 43 directly. The **critical** variant (Hamada, Kawai, Oda and Park 2014, arXiv 1408.4864) uses λ ≈ 0 and β_λ ≈ 0 near the Planck scale, the condition of leads 41 and 43. It needs a critical top pole mass of about 171.3 to 171.4 GeV, in line with this repository's 170.97 ± 0.48 GeV.
- **2025:** Planck + ACT DR6 + DESI give n_s = 0.9743 ± 0.0034, about 2σ above both models at N = 60. Several authors warn that the shift may reflect tension between data sets.

The story is the same as row E5: a minimal rule predicted the number before it was measured, and newer precision now strains it at about 2σ. Rows E9 and E10 ([iteration 154](iterations/iter-154-report.md)); lead 47.

## 2. A pattern the envelope did not show: which rules ever predicted these numbers

| number | rule | written | measured | outcome | now |
|---|---|---|---|---|---|
| Higgs mass | λ = β_λ = 0 at the Planck scale from asymptotic safety (E5) | 2009 | 2012 | came true (0.59σ) | strained, T 1.7 to 2.1 |
| tilt n_s | R² inflation (E9); Higgs inflation (E10) | 1981; 2007 | 2013 | came true | strained, about 2σ (ACT 2025) |
| cosmological constant | selection among universes (Weinberg 1987; Martel, Shapiro and Weinberg 1997, E11) | 1987, 1997 | 1998 | came true at its loose precision (positive, Ω_Λ/Ω_m = 2.17 below 3) | the verdict depends on how observers are counted (review 149, step 2) |
| weak mixing angle | unification with supersymmetry (1981; memory, not read, no row) | 1981 | LEP 1991 | agreed (memory) | the predicted partners were not found at the LHC |
| top mass | infrared quasi-fixed point of the top Yukawa (Pendleton and Ross 1981; Hill 1981) | 1981 | 1995 | **missed**: about 100 to 120 GeV and about 240 GeV in the Standard Model, as quoted by later reviews (summaries disagree) | negative prior art |

Every prediction of these numbers that came true came from a mechanism class: gravity at the Planck scale (M2g, M3), inflation, selection (M5), or unification with new particles (M2). None came from a formula fitted to values (M6). Two of the three that the repository can score are now strained at about 2σ by better data. The one decisive outside measurement for the M3 line is the top-quark mass; the one for inflation is r (about 0.003 to 0.005, within reach of LiteBIRD and CMB-S4-class experiments).

## 3. Families of the plan that were classified wrongly or left open

| family | status before | what this pass finds | status after |
|---|---|---|---|
| SEED-03 one scale | not supported, but only under a gate written after the values were seen (iteration 145) | the non-meeting of the Standard Model couplings is established since 1991 (Amaldi, de Boer and Fürstenau; Langacker and Luo; Ellis, Kelley and Nanopoulos; memory) | **closed by citation**; the verdict no longer rests on the post hoc gate |
| SEED-06 eigenvalues of one operator | held by the owner (lead 42) | in string compactifications on magnetised tori the Yukawa couplings are overlaps of eigenfunctions on a torus whose shape is the modulus τ (Cremades, Ibáñez and Marchesano 2004; memory), which ties SEED-06 to SEED-07 | still the owner's decision; its benchmark is now the modulus τ (rows E6 to E8) |
| SEED-07 geometry | narrowed by the Z6 quotient (iteration 136) | the modulus τ of modular flavour symmetry is the shape of a torus: the most developed geometric seed, with predictions in the envelope (E6 to E8) | reclassified: the published geometric seed belongs here |
| SEED-09 one scalar field | the Higgs does not drive the other couplings (H-Λ0) | the Higgs may drive inflation (section 1), which turns A_s into ξ and predicts n_s and r | reopened as an outside row (E10) |
| SEED-10 combinations | no form | a form that the records now support, for the owner to accept or reject: **SEED-05 + SEED-09 + SEED-07**, boundary conditions at the Planck scale (λ and β_λ near zero), the Higgs as the inflaton, and one modulus τ near a symmetric point for flavour. Its predictions are already in the envelope: E1 (top mass), E10 (n_s, r), E8 (ordering, δ, Σm, the matter surplus) | a candidate form, not tested |

SEED-01, 02, 04, 05 and 08 are unchanged (iterations 142, Λ5, 140 and 141, 115).

## 4. The 32 inputs by the mechanism that could make each an output

| inputs | mechanism class | a published rule with a prediction that came true? | in the envelope |
|---|---|---|---|
| m_H (λ) | criticality at the Planck scale, asymptotic safety | yes (2009) | E5 |
| m_t | the same condition | open | E1 |
| n_s, A_s (and r, not yet measured) | inflation | yes (1981) | E9, E10 |
| ρ_Λ | selection | yes, loosely (1997) | E11 |
| Ω_b | leptogenesis | no; reproduced only marginally | E8 |
| neutrino masses, angles, phases | modular flavour symmetry (one τ) | open | E6 to E8 |
| m_τ (with m_e, m_μ) | Koide relation | post hoc only | E3 |
| θ_QCD | axion (made dynamical, not computed) | consistent (θ ≈ 0), not a number | — |
| Ω_c | dark-matter production (freeze-out, misalignment) | no; each rule has its own free mass | — |
| α, α_s, sin²θ_W | unification | needs new particles | — |
| quark masses, CKM, m_e, v/M_Pl | none with a prediction | no | — |

About half of the inputs have a candidate mechanism with a rule that predicts. The core of five that every field feels (lead 44) is almost entirely in the last two rows: no rule predicts α, y_e or v/M_Pl.

## 5. A direction the records support: nature near symmetric points

Several inputs sit at or near a special value: λ and β_λ near zero at the Planck scale (leads 41, 43), θ_QCD below about 1e-10, ρ_Λ tiny against every particle scale. In flavour, the fitted modulus sits near the self-dual point τ = i in many models (Feruglio, "The irresistible call of τ = i", arXiv 2211.00659; the Criado and Feruglio model 1 has τ = 0.0117 + 0.9948 i). Near such a point the small quantities (the ratio of the two neutrino mass splittings, sin²θ13, sin²θ12 − 1/2) scale with the distance |τ − i|, and normal ordering follows (Feruglio 2022; Ding, Feruglio and Liu 2024, arXiv 2402.14915, for the other fixed points). In this picture, hierarchies come from a small distance to a symmetric point (Feruglio, Gherardi, Romanino and Titov 2021, arXiv 2101.08718). That is SEED-02 (hierarchies from moderate numbers) with a mechanism. Lead 48. The check it needs is a census of all 32 inputs with "special" defined before the values are looked at, and a null, because a pattern picked from favourable cases proves nothing.

## 6. Disagreements between measurements of our own inputs (a tenth kind of uncertainty)

| input | disagreement (search summaries) | what it touches here |
|---|---|---|
| neutron lifetime | beam 888.1 ± 2.0 s against magnetic bottle 877.8 ± 0.3 s, about 4 to 5σ (PSI workshop, September 2025) | the nuclear shape group of iteration 152 (neutron decay rate, helium fraction) |
| V_us, V_ud | first-row CKM unitarity deficit, about 2 to 3σ | the Cabibbo input |
| H0 | distance ladder 73.17 ± 0.86 against the CMB value near 67, above 5σ by some counts | the cosmological inputs, lead 45, rows E6 to E8 through the fits behind the Σm bound |
| n_s | Planck 0.9649 ± 0.0042 against Planck + ACT 0.9743 ± 0.0034 | rows E9, E10 |
| ⁷Li | Big Bang nucleosynthesis predicts 3 to 4 times what old stars show; most likely astrophysical | the nuclear-cosmology link |
| M_W | CDF 2022 against the other experiments (memory) | lead 43 only weakly (the error of M_W moves M_h* by 0.0015 GeV, iteration 150) |
| muon g-2 | **resolved in 2025**: the final Fermilab value agrees with the lattice-based Standard Model prediction | removes a former hint; nothing here depended on it |

A disagreement is not a measurement error and not a definition difference. The quoted average hides it, so its true error is larger than its stated one. Added as kind 10 of [`uncertainty-sources.md`](uncertainty-sources.md). None of the disagreements touches the top-mass prediction of lead 43.

## 7. What this pass did not find missing

Antimatter (lead 46, iteration 153), the shapes of dependence (iteration 152), the variation of constants in time (uncertainty kind 6), the number of generations and of dimensions (iterations 114, 115, 124, 132), the multiple-point principle (lead 41 prior art), the swampland (review 149) and the anthropic measures (review 149, step 2) are in the records.

## 8. Changes made with this review

Rows E9, E10, E11 in [`predictions.md`](predictions.md) ([iteration 154](iterations/iter-154-report.md)); leads 47 (inflation) and 48 (symmetric points) in [`leads.md`](leads.md); kind 10 in [`uncertainty-sources.md`](uncertainty-sources.md); the family table of [`lambda-verdict.md`](lambda-verdict.md); outside rows in the scoreboard of [`seed-framework.md`](seed-framework.md); probe 193.

## 9. Steps this opens, in order

1. **The census of symmetric points** (lead 48): for each of the 32 inputs, is it near zero, a fixed point or a critical boundary, with the definitions and a null written first. It confirms or kills the direction of section 5.
2. **Lead 42 against τ** (the owner's decision): does the spectral seed describe the lepton sector at least as well as one modulus, in bits.
3. **The form of SEED-10** (the owner's decision): accept, change or reject the form of section 3.
4. **Read NuFIT 6.0, table 1**, and compare the δ and octant predictions of E6 to E8 (review 149 left this open; the search summary says only that δ near 270° is favoured in inverted ordering and that normal ordering is consistent with CP conservation within 1σ).
5. **Watch:** the top mass at a threshold scan (E1); r from LiteBIRD and CMB-S4-class experiments (E9, E10); the dark-energy equation of state from DESI and Euclid (E6 to E8, lead 45); the ordering from JUNO; δ from DUNE and Hyper-K.

## Sources read in this pass (search summaries)

Inflation: ACT DR6 analyses (arXiv 2505.01129, 2505.04615, 2505.02407, 2510.18656); Bezrukov and Shaposhnikov (arXiv 0710.3755, 0812.4950); Hamada et al. (arXiv 1408.4864, 1504.04246, 2102.04617); Mukhanov (arXiv 1303.3925, astro-ph/0303077). Flavour: Feruglio (arXiv 2211.00659); Ding, Feruglio and Liu (arXiv 2402.14915); Feruglio, Gherardi, Romanino and Titov (arXiv 2101.08718); NuFIT 6.0 (arXiv 2410.05380). Top Yukawa fixed point: reviews hep-ph/9309293, 1411.7155. Tensions: CERN Courier on the PSI neutron-lifetime workshop; arXiv 2407.00122 and 2604.04715 (Cabibbo); SH0ES and CCHP 2025 summaries; Fermilab Muon g-2 final result and the 2025 Theory Initiative white paper (arXiv 2505.21476); lithium (arXiv 2601.12438, 2509.10721).
