# Iteration 164 (2026-12-07): the condition λ(M_Pl) = 0 stated for the short-distance top mass m_t(m_t)

Probe 203. The owner asked whether the 0.3 GeV definition error of row E1 can be removed. Literature first (framework core, step 1). This plan is committed before the script is run. Report: [`iter-164-report.md`](iter-164-report.md) (after the run).

## 1. The question

Row E1 (iteration 146) predicts the top **pole** mass at which λ(M_Pl) = 0: 170.97 ± 0.48 GeV. Its error budget:

| source | GeV |
|---|---|
| α_s ± 0.0009 | 0.357 |
| non-perturbative term between the measured mass and the pole mass | 0.3 |
| matching (λ ± 0.0003, y_t ± 0.0005) | 0.112 |
| M_h ± 0.11 | 0.053 |

The condition fixes the MS-bar top Yukawa coupling, which is a short-distance quantity. The pole mass enters only through the conversion, and the 0.3 GeV term comes with it. A threshold scan at a future electron-positron collider (W1) measures a short-distance mass.

**Question.** Stated for the MS-bar mass m_t(m_t), how sharp is the prediction? Does the best case of iteration 155 change?

## 2. What was read

Read level: an agent's reading of the arXiv HTML. Quotes are verbatim; the rest is summary.

| paper | content used |
|---|---|
| Buttazzo et al. 2013, arXiv 1307.3536 | Table 2: "M_t = 173.34 ± 0.76 ± 0.3 GeV". Caption: "M_t is also affected by a non-perturbative theoretical uncertainty of order Λ_QCD, that we quantify as ±0.3 GeV". §4.3 ties it to "the relation between the measured value of the top mass" and "the actual definition of the top pole mass used here". Eq. 57: y_t(M_t) = 0.93690 + 0.00556 (M_t − 173.34) − 0.00042 (α_s − 0.1184)/0.0007 ± 0.00050 (th), with QCD to three loops; "The central value would shift to 0.93446 if the estimated 4-loop QCD correction of [81] were added". §2.3: with an MS-bar top mass, "the relation between the pole and ms masses of top quark acquires a very large electroweak correction", and the paper works with the Yukawa coupling instead. §4.3 prefers to state the condition in the pole mass |
| Beneke, Marquard, Nason and Steinhauser 2016, arXiv 1605.03609 | abstract: the ambiguity of the pole mass itself (renormalon) "is around 110 MeV" |
| Marquard, Smirnov, Smirnov and Steinhauser 2015, arXiv 1502.01030 | eq. 14: M_t = m_t (1 + 0.4244 α_s + 0.8345 α_s² + 2.375 α_s³ + (8.49 ± 0.25) α_s⁴) = 163.643 + 7.557 + 1.617 + 0.501 + (0.195 ± 0.005) GeV, with α_s = α_s⁽⁶⁾(m_t) = 0.1088. "the four-loop term still gives a contribution of about 200 MeV". Converting a threshold (PS) mass to m_t(m_t) costs 23 MeV. Eq. 16: m_t(m_t) moves by 0.074 GeV per 0.001 in α_s(M_Z) at fixed PS mass |
| Simon 2016, arXiv 1603.04764 | ILC threshold scan: statistical 20 MeV with 100 fb⁻¹; total "at or below 100 MeV"; α_s: "2.7 MeV per 10^-4" |
| Alekhin, Djouadi and Moch 2012, arXiv 1207.0980 | use m_t(m_t) for stability because the pole mass "cannot be 'measured' with an accuracy better" than O(Λ_QCD); m_t(m_t) = 163.3 ± 2.7 GeV from the Tevatron cross-section (eq. 8) |
| Bednyakov, Kniehl, Pikelner and Veretin 2015, arXiv 1507.08833 | critical pole mass 171.44 ± 0.30 (+0.17 −0.36) GeV (criticality λ = β_λ = 0; M_H 125.7, α_s 0.1185). Table 2 and text: without the O(α_s⁴) term in the top matching the value is 171.24 GeV, so the four-loop QCD term moves the critical pole mass by +0.20 GeV |

**What this settles before any run.**
- The 0.3 GeV term relates a measured (Monte Carlo) mass to the pole mass.
- The pole mass also carries its own ambiguity of about 0.11 GeV.
- Neither term enters a prediction for m_t(m_t) compared with m_t(m_t) from a threshold scan. That comparison carries instead the 23 MeV conversion and the α_s dependence.
- No paper read states the λ(M_Pl) = 0 condition for m_t(m_t) with an error budget, so the number is computed here.

## 3. Instrument

- **Engine.** `seed.rgegpu` (three loops, float64, 800 steps) from μ = M_t with eqs. 55 to 60 of Buttazzo et al., as in iterations 146 and 159. M_crit is the pole mass at which λ(M_Pl) = 0, found by bisection (as in `match146.py`).
- **Conversion to m_t(m_t) (six flavours).** Solve M = m (1 + Σ_{k ≤ n} c_k a^k), with c = (0.4244, 0.8345, 2.375, 8.49) (eq. 14 of Marquard et al.), a = α_s⁽⁶⁾(m) and n = 3 or 4.
  - α_s⁽⁶⁾(m) comes from α_s⁽⁵⁾(M_Z), run with the four-loop β function (n_f = 5) to μ = m and taken as continuous there.
  - The two-loop decoupling term, (11/72)(α_s/π)², moves α_s by about 2 × 10⁻⁵ and is neglected.
- **Four-loop chain.** The four-loop QCD term enters the y_t matching as dy_t = −y_t c₄ a⁴ / (1 + c₁ a + c₂ a² + c₃ a³). The engine finds M_crit⁽⁴⁾ with this shift, and the n = 4 conversion gives m_crit⁽⁴⁾. The three-loop chain (no shift, n = 3) gives m_crit⁽³⁾.

## 4. Gates and reading, fixed now

- **G0 (engine).** At the reference point of Buttazzo et al. (M_t 173.34, M_h 125.15, α_s 0.1184, M_W 80.384), λ(M_Pl) must be within 0.0010 of −0.0143. M_crit⁽³⁾ at M_h 125.20, α_s 0.1180, M_W 80.3692 must be within 0.02 GeV of iteration 146 (170.97). If not, nothing is read.
- **G1 (conversion).** With a fixed at 0.1088 and n = 4, M = 173.513 must give m = 163.643 ± 0.003. α_s⁽⁶⁾(163.643) from α_s(M_Z) = 0.1185 must be within 0.0003 of 0.1088. If not, nothing is read.
- **G2 (four-loop shift).** M_crit⁽⁴⁾ − M_crit⁽³⁾ must be +0.20 ± 0.05 GeV (Bednyakov et al.).
  - If G2 fails, the four-loop chain is not read. m_crit is then taken from the three-loop chain with s = 0.20 GeV (the full pole shift, conservative).
- **Statistic.** m_crit = m_crit⁽⁴⁾ at M_h 125.20, α_s 0.1180, M_W 80.3692. Its error budget is built from half-shifts through the full four-loop chain:
  - matching x_m: λ ± 0.0003 and y_t ± 0.0005;
  - inputs x_in: α_s ± 0.0009 (in the running and in the conversion), M_h ± 0.11 and M_W ± 0.0133;
  - truncation s = |m_crit⁽⁴⁾ − m_crit⁽³⁾|.

  Then σ_pred = √(x_m² + x_in² + s²). There is no 0.3 GeV term and no 0.11 GeV term (section 2).
- **Described, not gated: the pole mass at a threshold scan.** M_crit⁽⁴⁾ ± √(x_m² + x_in,pole² + 0.11²): the pole-mass statement with only the renormalon term.
- **Bits (iteration 155 rule; described).**
  - The range is R_m = 150 GeV × dm/dM at M_crit, the image of E1's range under the local conversion, so the bits change only through σ.
  - σ_meas = 0.1 GeV, the threshold-scan precision of iteration 155 (Simon's total of at most 100 MeV, plus 23 MeV of conversion).
  - bits = log₂(R_m φ(0; √(σ_pred² + σ_meas²))).
  - The best case uses the bits of E14 in place of E1's 6.93 (E1 and E14 are one condition and are never counted together), plus 3.11 for r and 2.99 for δ, minus log₂ 14.
- **Reading.**
  - If σ_pred < 0.48 × dm/dM (E1's width in MS-bar units) and G0 and G1 pass, **row E14 is sealed**: m_t(m_t) = m_crit ± σ_pred. It is decided by a threshold scan (W1) and killed by a measured m_t(m_t) beyond 5σ of the combined budget, the same line as E1.
  - Otherwise nothing is sealed and a negative records that the short-distance mass does not sharpen E1.
  - Either way, an outcome line under E1 gives the four-loop shift of the pole-scheme value (G2). E1 itself is sealed and stays unchanged.
- **Today.** The measured top masses today are Monte Carlo or pole masses, and converting them brings back the 0.3 GeV term. The present tension of E1 (T = 2.12 and 1.68) therefore stands; only W1 can use E14.

## 5. Limits known before

- The conversion is QCD only. Eq. 57 is a fit in which QCD and electroweak parts are combined, so its three-loop QCD content may differ from the coefficients of Marquard et al. That residual is left inside the y_t ± 0.0005 term, which is kept.
- The truncation term s is close to an identity by construction (the same series enters the matching and the conversion): it checks the implementation, not the physics. G2 is the independent check against the literature.
- The α_s correlation between the prediction and a future measurement (both convert with α_s) is not modelled in the bits.
- The condition is λ(M_Pl) = 0, not λ = β_λ = 0 as in Bednyakov et al.
- The papers were read by agents. One analyst.
