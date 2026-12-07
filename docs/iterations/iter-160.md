# Iteration 160 (2026-12-07): S10, do the sealed rows hold together? Closed by citation, with one estimate

Probe 199. Node S10 of [`plan-graph.md`](../plan-graph.md). Framework core, step 7: the literature answers the question, so there is no run. The one number derived here is an estimate written out in §3, not a gated result. Report: [`iter-160-report.md`](iter-160-report.md).

## 1. The question

The rows of [`predictions.md`](../predictions.md) come from different authors. The candidate SEED-10 of iteration 155 joins three of them: λ(M_Pl) = 0 (E1), Higgs inflation (E10) and one modulus τ with leptogenesis (E8). Its best case, +9.6 bits, assumes all three land on their centres.

If the dots connect into one picture, the rows that picture uses must be able to hold at the same time. Six pairs are checked:
1. reheating against leptogenesis (E8 with E9, E10 and E12);
2. the Standard Model up to the Planck scale against heavy neutrinos (E1 with E8);
3. the swampland link of lead 45 against the Majorana rows;
4. E1 with E12.

## 2. What was read

Read level: an agent's reading of the arXiv HTML; "abstract" where only the abstract was read.

| paper | read | content used |
|---|---|---|
| Okada, Shimizu, Tanimoto and Yoshida 2021, arXiv 2105.14292 (row E8) | sections 1 to 7 | section 5: "the initial abundances of all right-handed neutrinos are zero"; "the reheating temperature of inflation is sufficiently higher than the mass of the heaviest right-handed neutrino"; the reheating temperature "must be higher than" O(10¹³) GeV; one-flavour approximation, all three heavy neutrinos included. Section 6: M1 = [1.5, 6.5] × 10¹³ GeV, M2/M1 = [1.6, 7.6], M3/M2 = [1.1, 1.6], m̃1 = [60, 61] meV |
| Bezrukov and Gorbunov 2012, arXiv 1111.4397 | full text | eq. 2: Higgs inflation reheats at about 6 × 10¹³ GeV "with uncertainty factor about two"; eq. 3: R² inflation at 3.1 × 10⁹ GeV; eq. 4: N_H = 57.66, N_R² = 54.37 |
| Gorbunov and Panin 2011, arXiv 1009.2448 | sections 1 to 3 | eq. 10: T_reh ≈ 3.1 × 10⁹ GeV for R² inflation; scalaron mass 1.3 × 10⁻⁵ M_P with M_P = 2.4 × 10¹⁸ GeV; production in scalaron decay "is effective only for neutrinos lighter than scalaron"; leptogenesis from "heavy seesaw sterile neutrinos of mass 10^12-10^13 GeV, produced in scalaron decays" |
| Bezrukov, Gorbunov and Shaposhnikov 2009, arXiv 0812.3622 | abstract, section 3.1 | Higgs inflation: radiation starts at T_r ≃ (3–15) × 10¹³ GeV |
| García-Bellido, Figueroa and Rubio 2009, arXiv 0812.4624 | beginning and end | "it is not possible to determine the reheating temperature without a careful numerical analysis with lattice simulations" |
| Davidson and Ibarra 2002, hep-ph/0202239 | abstract | thermal leptogenesis "requires a reheat temperature of the Universe T_{reh} > M_{nu_R} > 10^8 GeV" |
| Elias-Miró, Espinosa, Giudice, Isidori, Riotto and Strumia 2011, arXiv 1112.3022 | full text | eq. 7: (4π)² dλ/d ln μ = −2 Tr(y_ν y_ν† y_ν y_ν†) − 6 y_t⁴ + …; the neutrino Yukawas make "λ more negative at large scales μ above M_N"; stability needs M_N < 10¹⁴ GeV for m_ν ≈ 0.05 eV, "roughly ... y_ν<0.5"; the bound "holds only if RH neutrinos are the only new degrees of freedom" |
| Casas, Di Clemente, Ibarra and Quirós 1999, hep-ph/9904295 | abstract | stability "settles an upper bound on the Majorana mass for the right-handed neutrinos" |
| Ibáñez, Martín-Lozano and Valenzuela 2017, arXiv 1706.05392 | full text | assuming the conjecture of Ooguri and Vafa (no stable non-supersymmetric AdS vacuum): "a simplest scheme with 3 Majorana neutrinos would be ruled out"; Dirac neutrinos need a lightest mass below 7.73 meV (normal ordering) or 2.56 meV (inverted); extra very light particles "can substantially modify ... or eliminate the bounds"; with one extra Weyl fermion "Majorana neutrinos becomes viable as long as the lightest neutrino is lighter than" 10⁻² eV; "In the case of Majorana neutrinos the addition of an axion does not change things"; the conjecture: "a proof has not been found yet" |
| Gonzalo, Ibáñez and Valenzuela 2021, arXiv 2104.06415 | introduction | "the lightest neutrino must be Dirac and have a mass" m_ν1 ≲ Λ₄^{1/4} |
| SMASH letter, arXiv 1608.05414 (row E12; iteration 159) | full text | heavy neutrinos at the scale v_σ ≤ 1.2 × 10¹¹ GeV; reheating about 10¹⁰ GeV; the potential "may be completely stable" for low allowed top masses |

## 3. The pairs

| pair | what each side needs | verdict |
|---|---|---|
| E8 with E9 (R² inflation) | E8: reheating above about 10¹³ GeV, from a thermal bath, with zero initial abundance. E9: reheating at 3.1 × 10⁹ GeV | **excluded as written**, by four orders of magnitude. Heavy neutrinos can instead be made in scalaron decays, but only below the scalaron mass (3.1 × 10¹³ GeV, from 1.3 × 10⁻⁵ × 2.4 × 10¹⁸; my arithmetic). That is a different calculation: E8's δ windows were computed for the thermal case and do not carry over |
| E8 with E10 (Higgs inflation) | E8: reheating "sufficiently higher" than the heaviest neutrino. The heaviest neutrino is at least 2.6 × 10¹³ GeV (1.5 × 1.6 × 1.1; my product of the stated ranges). E10: about 6 × 10¹³ GeV within a factor of two, or 3 to 15 × 10¹³ GeV; one group says it cannot be fixed without lattice simulations | **marginal**: possible only at the low end of E8's masses and the high end of the reheating range |
| E8 with E12 (SMASH) | E12: heavy neutrinos below about 10¹¹ GeV (M = Y v_σ/√2 with v_σ ≤ 1.2 × 10¹¹ GeV and Y ≲ 1), reheating about 10¹⁰ GeV. E8: M1 ≥ 1.5 × 10¹³ GeV | **exclusive**: two different seesaw scales |
| E1 with E8 | E1: the Standard Model alone up to the Planck scale, λ(M_Pl) = 0. E8: heavy neutrinos from 1.5 × 10¹³ GeV with sizeable Yukawa couplings, which make λ more negative above their mass | **compatible, at a cost**. Estimate below: E8 lowers E1's top mass by at least 0.02 to 0.40 GeV, further from the measured 172.57 |
| lead 45 (swampland) with E6, E7, E8 | swampland, in the papers' setup (the conjecture of Ooguri and Vafa, only the Standard Model's light particles): Majorana neutrinos excluded; Dirac neutrinos with a lightest mass below 7.7 meV (normal ordering). E6 (Weinberg operator), E7 and E8 (seesaw) give Majorana neutrinos; E7's lightest mass, 10.9 meV, also fails the Dirac bound | **exclusive** in that setup. SMASH's seesaw (E12) is Majorana too, and its axion "does not change things". The link survives only with an extra very light fermion, or if the conjecture fails ("a proof has not been found yet"). A neutrinoless double-beta signal would establish Majorana neutrinos and remove the minimal link; E6 predicts m_ee = 47 meV |
| E1 with E12 | E12 works for any allowed top mass; its portal coupling is about 10⁻⁶ (iteration 159, the long paper) and its heavy neutrinos have Yukawas near 10⁻² (y² ≈ m M/v² ≈ 0.05 eV × 10¹¹ GeV/(174 GeV)² ≈ 1.7 × 10⁻⁴; my arithmetic) | **compatible**: at E1's top mass SMASH needs no stabilising threshold, and its new couplings barely change the running |

**The estimate for E1 with E8.**
- **Leading term.** At one loop it is eq. 7 of Elias-Miró et al. Above M1 it shifts λ at the Planck scale by Δλ ≈ −2 y₁⁴ ln(M_Pl/M1)/(16π²).
- **Coupling from E8.** y₁² = m̃1 M1/v² with E8's m̃1 = 60.5 meV and v = 174 GeV.
  - At M1 = 1.5 × 10¹³ GeV: y₁² = 0.030 and Δλ ≈ −1.6 × 10⁻⁴.
  - At M1 = 6.5 × 10¹³ GeV: y₁² = 0.130 and Δλ ≈ −2.6 × 10⁻³.
- **Effect on the top mass.** In the table of iteration 159, λ(M_Pl) falls by 0.0064 per GeV of top mass. The top mass that keeps λ(M_Pl) = 0 is therefore lower by 0.02 to 0.40 GeV.
- **Why this is a lower bound in size.** N2 and N3 only add: the trace is at least the square of its first diagonal element, and they are active above their own masses.
- **Limits.** Two-loop terms are left out, and so is the coupling's effect on y_t. It is an estimate, not a run.

## 4. Consequence

- **The sealed rows do not form one picture.**
  - E8, the only row that ties the neutrinos to the matter surplus, is excluded as written with R² inflation and is exclusive with SMASH.
  - It holds only marginally with Higgs inflation.
  - It lowers E1's top mass.
  - In the setup of the swampland papers, every row with Majorana neutrinos is excluded, including SMASH's seesaw.
- **SEED-10 (E1 + E10 + E8) is internally strained.** It needs Higgs inflation at the top of its reheating range, and E1 recomputed with E8's neutrinos, at least 0.02 to 0.40 GeV lower. The arithmetic of its best case is unchanged, because each row is scored against its own measurement. But the three gains come from one consistent picture only in that narrow corner.
- **The charge grows.** With E12 the envelope has 12 rows. By the rule of iteration 155 as written, the charge becomes log₂ 12 = 3.58 bits, so the best case is +9.4 bits.
- **For the owner (S5).** The form of SEED-10 should name E10, not R² inflation, as its inflation part, and should carry the E8 correction to E1.

## 5. Limits

- One reader. Davidson and Ibarra and Casas et al. were read as abstracts.
- The reheating of Higgs inflation is itself uncertain; one group says it needs lattice simulations.
- The swampland result rests on an unproven conjecture and on the stability of lower-dimensional vacua, which its authors call the "weakest point in the argumentation".
- The E1 shift is a one-loop estimate with N1 alone.
