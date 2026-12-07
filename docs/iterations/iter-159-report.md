# Iteration 159 report (2026-12-07): SMASH sealed as E12; the instability scale sits inside its window, by the model's construction

Plan (committed before the run): [`iter-159.md`](iter-159.md). Script: [`instability_scale.py`](../../experiments/2026-12-07-iter159/instability_scale.py), output: [`output-instability-scale.txt`](../../experiments/2026-12-07-iter159/output-instability-scale.txt). Probe 198. Described, not gated.

**Question.** At the measured top mass the Higgs potential of the Standard Model turns negative near 10¹¹ GeV. One published model, SMASH, puts the axion, the heavy neutrinos and inflation at about that scale. What does it predict, and is the coincidence of the two scales one of its outputs?

**Answer from the literature** (three papers by Ballesteros, Redondo, Ringwald and Tamarit, 2016 to 2019):
- **Sealed as row E12:** the scale v_σ = f_A is 3 × 10¹⁰ to 1.2 × 10¹¹ GeV, and from it:
  - axion mass 50 to 200 μeV;
  - n_s 0.962 to 0.966, running −7 to −6 × 10⁻⁴, r ≳ 0.004;
  - ΔN_eff ≈ 0.03;
  - reheating about 10¹⁰ GeV;
  - lightest heavy neutrino ≳ 5 × 10⁸ GeV.
- **The coincidence of scales is an input.**
  - v_σ is set by requiring the axion to be the dark matter.
  - The potential is made stable by a free threshold δ, chosen large enough for the top mass.
  - The authors call the closeness "extremely suggestive"; they do not derive it.
  - SMASH works for any allowed top mass, so the top threshold scan (W1) decides E1, not SMASH.
- **SMASH is a completion, not a seed.** It turns the dark-matter density, the baryon asymmetry and the inflation numbers into consequences of new fields and couplings; it does not reduce the inputs.

**Run** (`seed.rgegpu`, float64, three loops, 800 steps; the gate at the reference point of Buttazzo et al. passed with λ(M_Pl) = −0.014361):

| M_t (GeV) | λ(M_Pl) | Λ_I (GeV) |
|---|---|---|
| 170.97 (E1) | +0.00001 | 2.45 × 10¹⁶ (no instability below the Planck scale) |
| 171.50 | −0.00338 | 1.05 × 10¹³ |
| 172.00 | −0.00660 | 4.79 × 10¹¹ |
| 172.40 | −0.00918 | 8.38 × 10¹⁰ |
| 172.57 | −0.01028 | 4.49 × 10¹⁰ |
| 173.20 | −0.01437 | 6.62 × 10⁹ |

The values at 6,400 steps are identical to four digits.

| 10⁶ draws of all inputs | log₁₀ Λ_I/GeV: 16%, 50%, 84% | stable to M_Pl | Λ_I inside SMASH's window | Λ_I below E8's lightest heavy neutrino |
|---|---|---|---|---|
| A: M_t 172.57 ± 0.29 (Monte Carlo mass), with 0.3 for the pole relation | 9.93, 10.65, 11.63 | 0.18% | 27% | 98% |
| B: M_t 172.4 ± 0.7 (pole mass from the cross-section) | 9.85, 10.92, 12.65 | 3.3% | 19% | 88% |

**Reading.**
- At today's inputs the Standard Model turns unstable at about 4.5 × 10¹⁰ GeV, inside SMASH's window. That is what the model was built around, not something it predicts.
- Half a GeV in the top mass moves the scale by more than an order of magnitude. Between 170.97 GeV (E1, the potential flat at the Planck scale) and 172.57 GeV it falls from 10¹⁶ to 10¹⁰·⁶ GeV.
- E8's heavy neutrinos (above 1.5 × 10¹³ GeV) lie above the instability scale in 98% of the draws of case A, so they come too late to cure it. Their Yukawa couplings enter β_λ with the same sign as the top's.
- The other direction matters more. E1 assumes the Standard Model alone up to the Planck scale, and E8's neutrinos change the running above 10¹³ GeV. Whether E1's top mass survives E8 needs a calculation that includes them. That pair goes to S10.

**E12 at entry.**
- **n_s:** within 1σ of Planck 2018. Against Planck + ACT DR6 + DESI 2025 (0.9743 ± 0.0034) the measurement is +2.4σ to +3.6σ above the window, more strained than E9.
- **r and ΔN_eff:** open.
- **Axion mass:** open. The authors' own review of 2019 quotes 26.2 ± 3.4 μeV from a later estimate of the string contribution, below the sealed window. The window is soft; the row stands as written.

**What changes.**
- Row E12 is sealed, with its outcome line.
- Node S9 is closed.
- A new watch node, W5 (axion searches from 50 to 200 μeV), is added.
- One negative is recorded: the scale coincidence is an input.
- Lead 47 is annotated.
