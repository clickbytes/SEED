# Iteration 159 (2026-12-07): S9, the intermediate scale. SMASH read and sealed as E12; the Standard Model instability scale computed

Probe 198. Node S9 of [`plan-graph.md`](../plan-graph.md). This plan is committed before the run. Report: [`iter-159-report.md`](iter-159-report.md).

## 1. The question

At the measured top mass, the Standard Model Higgs potential turns negative far below the Planck scale. Iteration 158 left a question: does one new field near that scale also give the axion (dark matter), the heavy neutrinos (seesaw, leptogenesis) and inflation, and does it predict numbers that are not yet measured?

The published model that does this is SMASH. Two things are asked:
1. What SMASH predicts, with ranges, so that its predictions can be sealed as one row.
2. Whether the coincidence of its scale with the instability scale is an output of the model or an input.

## 2. What was read

Read level: an agent's reading of the arXiv HTML. The letter was read in full; the long paper and the review partly verbatim and partly from a summary, which is marked.

| paper | read | content used |
|---|---|---|
| Ballesteros, Redondo, Ringwald and Tamarit 2016, arXiv 1608.05414 (letter, "Unifying inflation with the axion, dark matter, baryogenesis and the seesaw mechanism") | full main text | eq. 6: "3×10^10 GeV ≲ vσ ≲ 1.2×10^11 GeV"; eq. 7: "50 μeV ≲ m_A ≲ 200 μeV"; section III: n_s "lies in the interval (0.962,0.966)", running "(−7,−6)×10^-4", N "(59,62)", "ξσ≲1 corresponds to r≳0.004"; section V: "ΔN_eff ≃ 0.03" (the case with both Higgs and σ in the inflaton, HHSI), reheating "O(10^10 GeV)"; section VII: "M1 ≳ 5×10^8 GeV", "just borderline compatible with stability"; section IV: the Standard Model quartic "becomes negative at h=ΛI∼10^11 GeV", stability restored by the threshold "δ≡λHσ²/λσ" with δ "above 10^-3–10^-1 (depending on the top mass)"; footnote 5: ΛI "is very sensitive to small variations of the top mass", and the potential "may be completely stable" for low allowed values; section VI: for the axion mass, "the main uncertainty arises from the string contribution" |
| the same authors 2016, arXiv 1610.01639 (long paper) | introduction and sections 2, 5.2 to 5.4 verbatim; the rest summary | introduction: "a new intermediate scale vσ ... of order vσ∼ΛI∼10^11 GeV, is extremely suggestive"; "a lower limit for the CMB tensor to scalar ratio around 0.01" (the summary of its eq. 68 gives lower ends 0.0038 and 0.0042, as the letter); topological defects "prevent us from an accurate axion mass prediction"; section 5.4: "M1 = fA Y11/√2 ≥ 5×10^8 GeV" |
| the same authors 2019, arXiv 1904.05594 (review) | sections 3, 5 to 7 partly verbatim | "mA≃(26.2±3.4)μeV" in section 6 (a later estimate of the string contribution); "ΔNνeff≃0.03"; "M1≳5×10^8 GeV" |

## 3. Answer from the literature (before the run)

**The predictions, sealed as row E12** of [`predictions.md`](../predictions.md), as written in the letter of 2016:
- a Peccei–Quinn scale v_σ = f_A of 3 × 10¹⁰ to 1.2 × 10¹¹ GeV;
- axion mass 50 to 200 μeV;
- n_s 0.962 to 0.966, running −7 to −6 × 10⁻⁴;
- r ≳ 0.004 (for ξ_σ ≲ 1);
- ΔN_eff ≈ 0.03;
- reheating about 10¹⁰ GeV;
- lightest heavy neutrino ≳ 5 × 10⁸ GeV.

**The coincidence of the scales is an input, not an output:**
- v_σ is set by requiring the axion to be the dark matter ("axion DM requires vσ=fA∼10^11 GeV").
- The Higgs potential is made stable by a threshold δ, a free combination of couplings chosen large enough for the measured top mass.
- The authors call the closeness of v_σ and Λ_I "extremely suggestive". They do not derive it.
- SMASH works for any allowed top mass (footnote 5), so the top threshold scan (W1) does not decide it. W1 decides between E1 (λ(M_Pl) = 0) and an unstable Standard Model, not for or against SMASH.

**SMASH is a completion, not a seed.** It turns the dark-matter density, the baryon asymmetry, A_s and n_s into consequences of a model with new fields and couplings. It does not reduce the 32 inputs to fewer.

## 4. The computation (committed before the run)

The Standard Model instability scale Λ_I is the first scale where λ turns negative. It is computed at today's inputs, so that the comparison with v_σ and the heavy-neutrino scales of E8 and E12 is on the record rather than from memory.

- **Instrument:** `seed.rgegpu` ([`compute.md`](../compute.md)), float64, three loops, 800 steps, started at μ = M_t with the couplings of Buttazzo et al. eqs. 55 to 60, run to M_Pl = 1.22e19 GeV. This is the same running as `rge134.py` (identical to 15 digits, `compute.md` section 3).
- **Inputs (as iteration 146):**
  - M_h = 125.20 ± 0.11 GeV;
  - α_s = 0.1180 ± 0.0009;
  - M_W = 80.3692 ± 0.0133 GeV;
  - matching λ(M_t) ± 0.00030 and y_t(M_t) ± 0.00050.
- **Top mass, two cases:**
  - (A) 172.57 ± 0.29 GeV (Monte Carlo mass), with 0.3 GeV added in quadrature for its relation to the pole mass, as in the error budget of E1;
  - (B) 172.4 ± 0.7 GeV (pole mass from the cross-section).
- **Gate (instrument):** at the reference inputs of Buttazzo et al. (M_t 173.34, M_h 125.15, α_s 0.1184, M_W 80.384), λ(M_Pl) must lie within 0.0010 of −0.0143. If not, nothing is read.
- **Statistic:**
  1. A table of Λ_I against the top mass at the central other inputs: 170.97 (E1), 171.5, 172.0, 172.4, 172.57, 173.2 GeV.
  2. For each case, 10⁶ Gaussian draws of all inputs: the 16th, 50th and 84th percentiles of log₁₀ Λ_I, and the fraction of draws stable up to M_Pl.
  3. The fraction of draws with Λ_I inside SMASH's window for v_σ (3 × 10¹⁰ to 1.2 × 10¹¹ GeV).
- **Not gated.** The comparison of scales is described, not scored. A coincidence of scales is not evidence for a seed, and no null is defined for it. The run exists to replace numbers from memory with numbers on the record.

## 5. Limits

- One reader. The long paper and the review were read only partly verbatim.
- The axion-mass window rests on estimates of the string network that have moved since 2016; the row is sealed as written in 2016.
- The instability scale depends on the top mass more than on anything else, and the relation between the Monte Carlo mass and the pole mass is not settled.
