# A varying Hubble parameter and a possible seed scale

**Provenance.** Independent research note from the owner's working folder, written in Polish on 2026-12-07 and translated into English; see [`README.md`](README.md). Not a registered SEED result. External sources are cited as the note cites them.

State on 7 December 2026. `H(t) = ȧ(t)/a(t)` is the instantaneous rate of relative change of the cosmic scale factor. `H₀ = H(t₀)` is its value in the present epoch. `H₀` is a model parameter and a reference point for the data, although `H(t)` is not constant over cosmic history.

Source: https://gs66-vdclambda.ndc.nasa.gov/education/graphic_history/hubb_const.html.

In a model with matter, radiation, curvature and a cosmological constant, with `a(t₀) = 1`, an example history is

`H(a)²/H₀² = Ω_r a⁻⁴ + Ω_m a⁻³ + Ω_k a⁻² + Ω_Λ`.

This equation belongs to ΛCDM. The cosmological constant `Λ` can be constant while `H(t)` changes as matter and radiation dilute. In other models the dark-energy component can change differently.

Sources: https://gs66-vdclambda.ndc.nasa.gov/education/graphic_history/hubb_const.html and https://pdg.lbl.gov/2025/reviews/rpp2025-rev-dark-energy.pdf.

## Quantities worth keeping apart

| Quantity | Meaning |
|---|---|
| `a(t)` | Cosmic scale factor, usually normalised to 1 today. |
| `z = a(t₀)/a(t_em) − 1` | Redshift of light emitted and observed, in the standard cosmological description. |
| `H(z)` | Expansion rate at the epoch corresponding to z. |
| `E(z) = H(z)/H₀` | Dimensionless shape of the expansion history. |
| `q_dec = −a ä/ȧ² = −1 − Ḣ/H²` | Dimensionless measure of acceleration or deceleration of the expansion. The symbol `q_dec` is distinct from `q = m_e/m_p` of the seed analysis. |
| `R_H(z) = c/H(z)` | Radius of the Hubble sphere. A length scale, not automatically an event horizon. |
| `cH(z)` | An acceleration scale that can be compared with another acceleration; agreement of numbers alone does not establish a mechanism. |

Source on the Hubble sphere: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EFEEEFD8D71E59F86DDA82FDF576EFD3/S132335800000607Xa.pdf/div-class-title-expanding-confusion-common-misconceptions-of-cosmological-horizons-and-the-superluminal-expansion-of-the-universe-div.pdf.

In SEED the comparison of the galactic acceleration scale `g†` with `cH₀/(2π)` has already been computed. An agreement of about 15% with about 20% uncertainty did not pass the registered test against chance matches (`p = 0.86`). A seed should not be derived from it. One could instead study the *course* of `g†(z)/(cH(z))` predicted by a concrete model over many epochs, if independent measurements of both quantities and control of systematics exist.

Local source: `docs/iterations/iter-114-report.md`, section C.

## Link to the fractal-speed hypothesis

If "scale of the field" means the **cosmic expansion background**, one can consider a trial model `R_g(z) = c_g(z)/c_γ(z) = F(H(z)/H*)`. Only the ratio is a dimensionless target of measurement, and `H*` must be fixed by theory or an independent measurement. A repeating pattern in `ln[H(z)/H*]` would be a feature of such a model, to be compared with observations at different redshifts. It does not follow from the standard Friedmann equation.

If the scale means the probe energy, other variables are appropriate, for example `E_γ/E*` for the photon and the gravitational-wave frequency relative to its own scale. `H(z)` and the probe energy can change together, so the model must give the dependence on both; otherwise different causes of a signal delay become indistinguishable.

The simplest checkable form of a common-cause hypothesis is `R_g(z) = F_g(s(z))`, `alpha(z) = F_α(s(z))`, `m_e/m_p(z) = F_m(s(z))`, `H(z)/H₀ = F_H(s(z), z)`. The functions, the evolution `s(z)` and the cosmological conditions must be fixed before the comparison with data. Even with a constant seed, H(z) usually changes, because the cosmos passes through epochs with different contents of matter and radiation.
