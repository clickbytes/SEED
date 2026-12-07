# The electron-to-proton mass ratio as a candidate coordinate of the seed

**Provenance.** Independent research notes from the owner's working folder (`research/`), written in Polish on 2026-12-07 and translated into English for the repository. They are notes, not results of a registered SEED iteration: nothing here is in [`findings/`](../../findings/README.md), and statements are the notes' own unless a repository record is cited. The scripts in [`a4-composite-seed/`](a4-composite-seed/) were re-run on 2026-12-07 and reproduce the numbers quoted (see [`a4-composite-seed/README.md`](a4-composite-seed/README.md)). External sources are cited as the notes cite them; they were not re-read for this translation.

State of the search on 7 December 2026. The aim is to check whether `q = m_e/m_p` can be put into the hypothesis of a single parameter that fixes other quantities. This is an independent analysis of data and formulas, with no new fit to astronomical observations. It collects representative, independent classes of measurement, not every paper in the world.

Companion notes: [`SPEED-OF-LIGHT.md`](SPEED-OF-LIGHT.md) (E = mc^2 and c), [`FRACTAL-SPEED.md`](FRACTAL-SPEED.md) (a scale-dependent speed as a trial model), [`HUBBLE-EXPANSION.md`](HUBBLE-EXPANSION.md) (a varying Hubble parameter), and [`a4-composite-seed/`](a4-composite-seed/README.md) (a discrete-plus-continuous seed for the Yukawa matrices, tested against masses and CKM).

## 1. The quantity and its convention

CODATA 2022 gives `m_p/m_e = 1836.152673426(32)`, relative uncertainty `1.7×10⁻¹¹`. The inverse is `q = m_e/m_p ≈ 0.0005446170214888`. The symbol `μ` is used inconsistently in the literature: some authors mean `m_p/m_e`, others `m_e/m_p`. For small changes `Δln q = −Δln(m_p/m_e)`. All comparisons below refer to the absolute value of the logarithmic change or state the convention explicitly.

Source: https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf, table of CODATA 2022 values.

Spectroscopy of `HD+` and `H2+` gives other routes to this ratio. A 2025 paper on `H2+` compares its result with CODATA and with `HD+` spectroscopy. Their agreement tests the technique and molecular theory; it does not derive the mass ratio from first principles. The measurements can share inputs and be correlated, so each quoted value should not be treated as an independent draw of the "seed".

Source: https://www.nature.com/articles/s41586-025-09306-2.

## 2. Measurements of change in time and space

| Class | Representative result | What it actually constrains |
|---|---|---|
| Atomic clocks on Earth | `d ln(m_p/m_e)/dt = (−8 ± 36)×10⁻¹⁸/yr` in a published 2021 analysis | Local drift over the observing period, given a model of the sensitivity of the transitions to `alpha`, the mass ratio and nuclear parameters. |
| Methanol in the absorber PKS 1830−211 at `z≈0.89` | `|Δμ/μ| < 3.6×10⁻⁷` at `3σ` | The difference between a distant system and the laboratory along one line of sight; the analysis includes errors of the observing setup. |
| H₂ and HD in several absorbers at `z≈2–4.2` | A combined review gives a change below about `5×10⁻⁶` at `3σ` | Change along several distant lines of sight, limited among other things by wavelength calibration. |
| Local value | `m_p/m_e` from CODATA 2022 at `1.7×10⁻¹¹` relative | Today's value. Precision of the value alone gives no limit on drift. |

Sources: https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.126.011102, https://doi.org/10.1051/0004-6361/202140531, https://www.nat.vu.nl/~wimu/Publications/AA-H2data.pdf and https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf.

A newer analysis of the single system QSO 0347−383 reports about `10⁻⁹`, a much tighter result. Older studies of the same class of spectra point to a limit set by calibration errors of parts per million. Before the newer number enters a combined conclusion, one has to check whether the single-system analysis models wavelength-scale distortions and the structure of absorption components as rigorously. This note does not give it the status of a shared, confirmed limit.

Sources: https://arxiv.org/abs/2402.01983 and https://doi.org/10.1051/0004-6361/201014835.

## 3. Theoretical dependence

In the Standard Model the electron has approximately `m_e = y_e v/√2`. The proton is a bound state of QCD. Its mass has the general form `m_p = Λ_QCD F(m_u/Λ_QCD, m_d/Λ_QCD, m_s/Λ_QCD, alpha, ...)`. Hence

`q = (y_e/√2) (v/Λ_QCD) / F(...)`.

Differentiating logarithmically, a local change of `q` is the sum of changes of the electron Yukawa, of `v/Λ_QCD`, of the ratios of quark masses to the QCD scale and of smaller corrections. One measurement of `q` is therefore one equation in many unknowns. Without a theory that links these changes, they can compensate.

Source for the role of the components of the proton mass: https://journals.aps.org/prd/abstract/10.1103/PhysRevD.104.076010.

In the present one-percent approximation of SEED iteration 123, with the other inputs fixed and defined at `M_Z`, the exponent `d ln q/d ln alpha_s(M_Z)` is about `−5.44`, and the exponent in `y_e` is `+1`. The model gives a zero exponent in `v/M_Pl`, because at fixed dimensionless inputs the electron mass and the proton scale grow together. The exponents in `alpha` and `sin²(theta_W)` are about `−0.39` and `+0.27`; their meaning depends on the chosen basis of inputs at `M_Z`. These are local derivatives of a one-loop model, not measurements of those derivatives.

Local source: `experiments/2026-12-07-iter123/output-scale123-rev2.txt`, row 20, and `docs/iterations/iter-123-report.md`.

## 4. Three versions of the hypothesis

**Version A: `q` is the seed.** Define `s = ln(q/q₀)`. Then `q = q₀eˢ` is an identity. The CODATA data give only `s = 0` for the chosen reference point. No other constant is predicted. One would need derivatives `d ln alpha/ds`, `d ln(m_pi/Λ_QCD)/ds` and the like, stated independently of the measurements used to test them.

**Version B: one parameter drives several inputs.** Take `ln y_e = ln y_e0 + a_e s` and `ln alpha_s(M_Z) = ln alpha_s0 + a_s s`, holding the other inputs fixed for now. SEED then gives `d ln q/ds ≈ a_e − 5.44 a_s`. A measurement of `q` fixes only this combination. For example `a_e ≈ 5.44 a_s` keeps `q` nearly constant although both components change. Having one parameter is not enough for a prediction until a theory gives `a_e/a_s`.

**Version C: a concrete testable hypothesis.** A theory states in advance the response vector `a_i = d ln x_i/ds`. Independent observations supply different equations `Δ ln O_j ≈ (Σ_i E_ji a_i) Δs`, where `E_ji` is the sensitivity matrix. One needs a measurement of at least one quantity besides `q`, preferably `alpha` and a sensitivity to light quarks, and a test in another epoch or environment. If `s` is the only variable describing these sources, the predicted ratios of changes must be the same for many independent sources.

**Relation to iteration 127 of the repository.** Its path D1 scales all fermion masses with the Higgs field value and keeps `alpha` and `Λ_QCD` fixed. The report of iteration 127 finds on that path the window in which hydrogen is stable and the deuteron bound at the same time, but does not compute `q`. If one adds the corrected proton-mass model of iteration 123 and scales the strange-quark mass consistently too, then locally `m_p ∝ e^{0.08s}` and `m_e ∝ eˢ`, so `q/q₀ ≈ e^{0.92s}`. This is a **small-change approximation with the QCD scale frozen**, not an extra measurement and not an exact extrapolation to the edges of the D1 window. The methanol measurements at `z≈0.89` would give on this path roughly `|Δs| ≲ 3.9×10⁻⁷` at `3σ`, if `s` changes in time and the observed system belongs to the same family of physics. A value of `s` constant in time could fix today's `q`, although limits on drift would not test it.

Local sources: `docs/iterations/iter-127-report.md`, `experiments/2026-12-07-iter127/line127.py` and `experiments/2026-12-07-iter123/scale123.py`.

## 5. What can already be substituted

The simplest example of "substituting" the number itself shows the limit of numerology. `6π⁵ = 1836.1181087` lies close to the measured `m_p/m_e = 1836.152673426(32)` but differs by `1.88×10⁻⁵` relative. That is more than a million times the relative uncertainty of CODATA. Such a resemblance can suggest a hypothesis only when a theory derives `6π⁵` independently and predicts the missing correction. Fitting the correction after seeing the data is not a test.

Source of the measured value: https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf.

In a model where **only** `alpha_s(M_Z)` varies, the methanol limit `|Δln q| < 3.6×10⁻⁷` translates locally into `|Δln alpha_s(M_Z)| ≲ 6.6×10⁻⁸`. This is not a direct observation of `alpha_s` in a distant galaxy. If `y_e`, the quarks or the basis of scales change at the same time, the result disappears through possible compensation. Likewise the local CODATA measurement at `1.7×10⁻¹¹` does not constrain the past `s`.

One can also define `s = ln(q/q₀)` and state that the methanol observations at `z≈0.89` limit `|s|` there to about `3.6×10⁻⁷` at `3σ`. Such a definition is a useful coordinate of description, but it does not yet explain the value `q₀ ≈ 0.000544617`, nor does it predict `alpha` or the binding of the deuteron.

## 6. The nearest test of the idea

1. Write down before the analysis a concrete model `x_i(s)`, distinguishing the local value `s₀`, the drift `ds/dt` and any spatial dependence. A seed constant in time can determine the constants, but drift data do not test its value.
2. Predict the sensitivities of `q`, `alpha` and at least one nuclear quantity independently. Do not derive the coefficients from the same measurements that later serve as confirmation.
3. Match epochs and lines of sight. Limits from the laboratory, a white dwarf, PKS 1830−211 and other quasars probe different conditions. They must not be averaged as if they were repetitions of the same experiment.
4. Include the correlations of CODATA and spectroscopic measurements and the models of astronomical calibration. For primordial nucleosynthesis, include in addition the dependence on `m_e`, on the difference `m_n − m_p`, on the deuteron binding energy and on the cosmological parameters.

Sources: https://pdg.lbl.gov/2024/reviews/rpp2024-rev-bbang-nucleosynthesis.pdf, https://journals.aps.org/prc/abstract/10.1103/PhysRevC.83.045803 and the measurement papers above.

## Conclusion

`m_e/m_p` is a good observable for **testing** a seed hypothesis, because it is dimensionless, measured precisely locally and available in the spectra of distant systems. At present it does not look like a derived universal number. Its local value and the limits on drift do not by themselves single out one cause. The most decisive step would be a model that states in advance a common vector of changes of `q`, `alpha` and nuclear quantities, checked on independent data.
