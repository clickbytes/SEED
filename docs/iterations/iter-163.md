# Iteration 163 (2026-12-07): S2, can a census of symmetric points decide lead 48? Closed by citation; its testable form sealed as E13

Probe 202. Node S2 of [`plan-graph.md`](../plan-graph.md). Literature first (framework core, step 1). The literature answers the design question, so the census is not run (step 7). Report: [`iter-163-report.md`](iter-163-report.md).

## 1. The question

Lead 48 says nature sits near symmetric or critical points:
- λ and β_λ near zero at the Planck scale;
- θ_QCD below 10⁻¹⁰;
- a tiny ρ_Λ;
- the flavour modulus near τ = i.

Review 154 flagged this as "a pattern picked from favourable cases", and node S2 asked for a census of the 32 inputs. "Special" would be defined first, and a null would say whether there is an excess. Before writing that plan: has such a census been done, and can it decide anything?

## 2. What was read

Read level: an agent's reading of the arXiv HTML; "abstract" where only the abstract was read.

| paper | read | content used |
|---|---|---|
| Giudice, McCullough and You 2021, "Self-Organised Localisation", arXiv 2105.08617 | abstract, sections 1 to 4, 5.1 verbatim; later sections summary | §1: the Higgs naturalness problem, the cosmological constant and Higgs metastability "all share one feature in common: criticality"; "the cosmological evolution of empirical parameters is towards criticality". §3.3, on the boundary conditions: "we have no way to assign any meaningful measure of their likelihood in theory space". §3.4: the critical values "do not correspond to enhanced symmetries". §4: the Standard Model couplings "lie critically at the edge of a metastability region". Eq. 4.6: the Hubble rate during inflation, log₁₀(H₀/GeV) = 9.8 + 0.7(m_h − 125.10) − 1.0(m_t − 173.34) + 0.3(α_s − 0.1184)/0.0007, with "an intrinsic order-one uncertainty". §3.6: "H₀ = √r 2.58×10¹⁴ GeV". §4.2: r is "beyond the reach of next-generation CMB experiments". Eq. 3.30: T_RH = √(H₀/10⁸ GeV) × 9 × 10¹² GeV. Figure 8: consistent with the Higgs and top masses "at the 1-σ to 3-σ levels" |
| Froggatt and Nielsen 1995, hep-ph/9511371 | abstract | two degenerate minima, one at the Planck scale: top 173 ± 5 GeV, Higgs 135 ± 9 GeV; "a special case of what we call the multiple point criticality principle" |
| Feruglio 2022, "The irresistible call of τ = i", arXiv 2211.00659 | full text | many fitted models "prefer to live close to the self-dual point τ=i"; small quantities scale linearly with the distance; of 27 CP-invariant fits, "Two thirds ... fall close to the self-dual point"; "The quoted error has no statistical meaning"; no null or random scan |
| INSPIRE searches (criticality, multiple point principle, statistics of Standard Model parameters) | abstracts | no census of Standard Model parameters with a null. Nearest: Steingasser 2024 (arXiv 2405.02415, a review of near-criticality, no test); Garcés, Goertz, Lindner and Pastor-Gutiérrez 2025 (arXiv 2506.15919, tuning in critical-phenomena terms); a 2006 paper on low-energy supersymmetry near the critical line (hep-ph/0606105) |

## 3. Answer

**No census with a null exists in print, and one cannot decide the lead.**
- **The null needs a measure on parameter space.** The authors of the mechanism behind lead 48 state that they have "no way to assign any meaningful measure". Feruglio's preference for τ = i has no null either.
- **The verdict is set by the prior.** For θ_QCD below 10⁻¹⁰ (my arithmetic):
  - a uniform prior on [0, π] gives p = 3 × 10⁻¹¹;
  - a log-uniform prior on [10⁻²⁰, π] gives p = 0.49, and the arbitrary lower end sets that number too.

  Every small input behaves this way. A census would measure the prior, not nature.
- **The special points are partly a choice of coordinates.** In the mechanism, the critical values "do not correspond to enhanced symmetries" (§3.4).
- **The census therefore cannot meet lead 48's kill line,** nor confirm the lead. It is not run.

**The lead has a testable form, which is sealed as row E13.** Self-organised localisation explains near-criticality of the Higgs couplings by inflation. In return it fixes the Hubble rate during inflation from the measured masses (eq. 4.6). That gives three numbers.

| top mass (GeV) | log₁₀ H₀/GeV | r | T_RH (GeV) |
|---|---|---|---|
| 172.57 | 10.47 | 1.3 × 10⁻⁸ | 1.5 × 10¹⁴ |
| 172.4 | 10.64 | 2.8 × 10⁻⁸ | 1.9 × 10¹⁴ |

These use M_h 125.20 and α_s 0.1180, with eqs. 4.6 and 3.30 and §3.6 (my arithmetic). The authors add "an intrinsic order-one uncertainty" on H₀.

## 4. Consequence

**The fork on r.** E9, E10 and E12 predict r of 0.003 to 0.005. That needs H₀ near 10¹³·² GeV, nearly three decades above E13. One measurement decides between "criticality from inflation" (no tensor modes) and R², Higgs or SMASH inflation (tensor modes within reach). This is W2, which now decides four rows.

**Reheating.** E13's reheating, about 1.5 × 10¹⁴ GeV, is high enough for E8's leptogenesis (above 10¹³ GeV), unlike E9 and E12 (iteration 160).

**Records.**
- Lead 48 is annotated: a census cannot decide it, and its testable form is E13.
- Node S2 is closed.
- With 13 rows, the charge of iteration 155 becomes log₂ 13 = 3.70 bits, so the best case is +9.3 bits.
- The census can still be run if the owner names the priors. Its result would then be a statement about those priors.

## 5. Limits

- One reader. Froggatt and Nielsen was read as an abstract, the INSPIRE hits as abstracts.
- Eq. 4.6 is a linear expansion around 173.34 GeV.
- The sealed row uses the paper's central formula. The "order-one uncertainty" is not given a number by the authors.
