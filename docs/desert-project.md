# Project DESERT: is the gap between the top quark and the Planck scale empty, and can that be tested?

Charter, 2026-12-07 (iteration 165, at the owner's request). **Nothing is run here.** This file says what the project is, what it would compute, and what it can and cannot decide. Every paper behind it is in the reading table of [`iterations/iter-165.md`](iterations/iter-165.md). Numbers marked "arithmetic" are mine, from the cited formulas with constant couplings; work package P2 replaces them with computed ones.

**Continued elsewhere (2026-12-07, the owner's request).** The work packages of this charter are carried out in a separate repository, `dessert`, a fork of this one by shared git history at commit `b99c7de` (tag `seed-fork-point` there). It takes the charter, the running engine, rows E1 and E14 and the reading table, and uses its own way of working (one folder per study, plans frozen by hash, gates and reading levels checked by a tool). This file stays as the charter's first version; nothing of P1 to P8 is run in this repository.

## 1. Why this project

- **The hidden assumption.** Rows E1, E2, E5, E13 and E14 of [`predictions.md`](predictions.md) carry the Higgs self-coupling λ from the top mass to the Planck scale, across 17 decades of energy in which nothing has been measured. They assume that nothing in that gap changes the running. Iteration 148 described the gap ("the desert") as a fact; no iteration named it as the shared assumption of the rows.
- **The rows already disagree about it.** E8 puts heavy neutrinos near 10¹³ GeV and E12 puts a new scale near 10¹¹ GeV. Iteration 160 found that the rows "do not form one picture"; the desert is the common root of those clashes.
- **It can be written as one number.** Section 2 turns "the desert is empty" into a budget on a sum, and the top mass into a meter of that sum.

## 2. The desert as a formula

**Conventions.** V = λ|H|⁴, so m_h² = 2λv² with v = 246 GeV and λ(M_t) = 0.126 (the convention of `seed.rgegpu`). A real singlet S enters as ½ λ_hS S²|H|² + ¼ λ_S S⁴.

**Ledger 1, the coupling.**

```
λ(M_Pl) = λ_SM(M_Pl) + D,      D = Σ_i [ ∫ from M_i to M_Pl of Δβ_i d ln μ  +  δλ_i ]
```

- λ_SM(M_Pl) is the Standard Model alone, run from the measured masses.
- D is the sum of the **transfers** of everything else. A particle of mass M_i contributes a slow transfer (its term in the β function, from M_i upward) and possibly a sudden one (a tree-level jump δλ_i at its threshold).

| resident | slow transfer, 16π² Δβ_λ | sudden transfer δλ | source |
|---|---|---|---|
| real scalar singlet | + ½ λ_hS² | λ_hS² / (4 λ_S) if it has a vacuum value | Lebedev 2012, eqs. 13, 15; Khan and Rakshit 2014 |
| complex scalar singlet, coupling 2 λ_HS H†H S†S | + 4 λ_HS² | λ_HS² / λ_S | Elias-Miró et al. 2012, eqs. 3, 5 |
| right-handed neutrinos | − 2 Tr(y_ν y_ν†)² (plus terms ∝ λ) | none | Elias-Miró et al. 2011, eq. 7 |
| Higgs inflation (non-minimal coupling ξ) | changed above M_P/ξ | a jump at M_P/ξ that is "a new independent coupling constant" | Bezrukov, Rubio and Shaposhnikov 2014, §III.1, eq. 15 |
| supersymmetry broken at m̃ | the desert ends at m̃ | λ(m̃) = ¼ (g₂² + ⅗ g₁²) cos² 2β | Giudice and Strumia 2011, eq. 5 |

Two properties matter for everything below.
- **Bosons add, fermions subtract.** A scalar raises λ(M_Pl); a fermion with a Yukawa coupling lowers it.
- **The sudden transfer does not decouple.** It "does not depend on the singlet mass" and "persists even in the decoupling limit" (Elias-Miró et al. 2012). A heavy scalar can therefore shift λ at any scale and leave no other trace at low energy.

**Ledger 2, the mass term.** Every heavy particle coupled to the Higgs also shifts the Higgs mass term: δm_h² ≈ (coupling² / 16π²) M² × (a logarithm) (Farina, Pappadopulo and Strumia 2013, eqs. 9, 25; Vissani 1997, eq. 1). Requiring δm_h² ≲ m_h² ("finite naturalness") bounds the masses from above: right-handed neutrinos below 0.7 × 10⁷ GeV, a scalar singlet below a few hundred GeV, weak multiplets below about 1 TeV. This ledger is a criterion, not a measurement. It is the form the v/M_Pl question (lead 30) takes inside the desert.

**The hypothesis.** H_D, "the desert is empty": |D| is smaller than the budget B of section 3. H_O, "an oasis": the Standard Model ends at an intermediate scale, most naturally near 10¹⁰ to 10¹¹ GeV, where five independent scales fall:
- the instability scale, 4.5 × 10¹⁰ GeV (iteration 159);
- the Peccei–Quinn window, 10⁹ to 10¹² GeV;
- the largest supersymmetry-breaking scale that still gives the measured Higgs mass, "roughly 3 × 10¹¹ GeV" (Bagnaschi et al. 2014);
- the lower bound from thermal leptogenesis, 5 × 10⁸ to 2 × 10⁹ GeV;
- the singlet that cures the instability, which must be "smaller than the instability scale".

## 3. The budget and the meter (arithmetic on numbers already in the repository)

- **Slope.** λ_SM(M_Pl) falls by 0.00643 per GeV of top pole mass (iteration 159: +0.00001 at 170.97, −0.01028 at 172.57).
- **Budget.** E14 is ± 0.29 GeV in m_t(m_t), so **B = 0.0019**. With α_s known to ± 0.0001 it would be 0.0008. B is 1.5% of λ(M_t).
- **The meter.** If λ(M_Pl) = 0 holds, then **D = −λ_SM(M_Pl)**, and the top mass measures the content of the desert.

| | D_obs | in budgets |
|---|---|---|
| today, Monte Carlo mass 172.57 (total σ 0.75 GeV, iteration 146) | +0.009 ± 0.005 | 4.7 ± 2.5 |
| today, pole mass from the cross-section 172.4 ± 0.7 | +0.008 ± 0.005 | 4.2 ± 2.8 |
| after a threshold scan (0.1 GeV), α_s as today | ± 0.0020 | a deficit of 0.009 would be 4.4σ |
| after a threshold scan, α_s to ± 0.0001 | ± 0.0011 | 8.5σ |

These use the four-loop pole value of iteration 164 (171.15 GeV). D_obs = 0 is row E14. Today's value restates the known 2σ tension. Its sign is new information for this project: **if criticality holds and the top mass stays where it is, the desert must hold bosons, with a total transfer near +0.009.** Fermions make it worse.

## 4. Ledger v0: who has to live in the desert

The Standard Model cannot explain five facts. Each needs at least one resident. The table gives the least costly known resident and its transfer.

| fact | resident | mass | transfer to λ(M_Pl) | ledger 2 | who sees it |
|---|---|---|---|---|---|
| neutrino masses | heavy right-handed neutrinos (seesaw) | 10⁹ to 10¹⁴ GeV | 0 up to 10¹³ GeV; −0.05 B at 1.5 × 10¹³; −1 B at 6.8 × 10¹³; −2.1 B at 10¹⁴ (arithmetic, one neutrino, m_ν 0.05 eV). Published bound: "M_N < 10¹⁴ GeV for m_ν ≈ 0.05 eV" | allowed only below 0.7 × 10⁷ GeV | nothing directly |
| | light sterile neutrinos (νMSM) | below the electroweak scale ("M₂,₃ < 12 GeV" in 2005) | 0 | satisfied | SHiP (accepted by CERN's Research Board in 2024; "plans to sail ... in 2031") |
| dark matter | thermal scalar through the Higgs portal | 0.06 to 4.5 TeV | positive: λ_hS = 0.24 at 795 GeV gives λ(M_Pl) = 0 at M_t 173.1 (Khan and Rakshit, table 2), and that point lies on the relic-density line | a few hundred GeV at most | direct detection: σ_SI ≈ 8.5 × 10⁻⁴⁶ cm² on the relic line, against LZ's 2.2 × 10⁻⁴⁸ at 40 GeV, about 4 × 10⁻⁴⁷ at 800 GeV if scaled with the mass: **excluded by a factor near 20 (arithmetic, to be checked in P4)** |
| | keV sterile neutrino (νMSM) | 2 to 5 keV in 2005 | 0 | satisfied | an X-ray line |
| | axion | 10⁻⁶ to 10⁻³ eV; its scale f_a at 10⁹ to 10¹² GeV | slow: 0 (portal ≲ 10⁻¹⁵ for naturalness). Sudden: free, and it is what SMASH uses | needs a tiny portal | haloscopes (W5) |
| matter surplus | thermal leptogenesis | lightest heavy neutrino above 5 × 10⁸ to 2 × 10⁹ GeV | 0 unless above 4 × 10¹³ GeV | violated by 10⁵ to 10¹⁸ (arithmetic, ∝ M³) | nothing directly |
| | sterile-neutrino oscillations (νMSM) | GeV | 0 | satisfied | SHiP |
| inflation | the Higgs with coupling ξ | new scale M_P/ξ: 1.6 × 10¹⁵ GeV (ξ 1500) to 1.6 × 10¹⁷ (ξ 15) | a free jump; −0.008 to −0.029 in the paper's table 1, which is **4 to 15 B** | — | r (W2) |
| | the scalaron of R² inflation | 3.1 × 10¹³ GeV (iteration 160) | not read yet (P6) | — | r (W2) |
| gravity | Planck-suppressed operators | M_Pl | none on the running; they can change the vacuum lifetime from 10⁷¹⁴ to 10⁻²¹² ages of the Universe (Branchina and Messina 2013) | — | nothing |

Three things follow before any run.
1. **Neutrino masses, dark matter and the matter surplus do not force a transfer.** The νMSM shows a version of each with zero transfer and no new scale ("no new energy scale is introduced"). So H_D is not excluded by the facts that need new physics.
2. **The one resident that would fill the meter is ruled out as dark matter.** A thermal Higgs-portal scalar near 0.8 TeV supplies almost exactly the missing +0.009, and direct detection excludes it by a factor near 20 (arithmetic). A boson that fills the meter must then be something that is not a thermal relic.
3. **Higgs inflation is itself a resident.** Its jump at M_P/ξ is free and several budgets large, so the pair "E1 and E10" in SEED-10 is one clean test only if that jump is assumed to be below B. This is a new condition on node S5.

## 5. The sealed rows, by camp

| camp | rows | what they need |
|---|---|---|
| need an empty desert | E1, E2, E5, E14 (λ(M_Pl) = 0); E13 (criticality from inflation, which uses Standard Model running up to about 3 × 10¹⁰ GeV) | \|D\| < B |
| need it and add to it | E10 (Higgs inflation) | \|D\| < B apart from its own free jump |
| populate it | E8 (heavy neutrinos at 1.5 to 6.5 × 10¹³ GeV: 0.08 to 1.3 B by iteration 160, and ledger 2 violated); E12 (SMASH: a threshold at about 10¹¹ GeV, "works for any allowed top mass"); E9 (the scalaron, transfer not read) | an oasis |
| indifferent | E3, E6, E7, E11 | — |

The published form of H_D is the list of Shaposhnikov 2007 ("Is there a new physics between electroweak and Planck scales?"): nothing but the Higgs at colliders; one neutrino lighter than O(10⁻⁵) eV; a "negative result for the WIMP and axion searches"; an X-ray line; "no sign of proton decay"; two nearly degenerate singlet leptons. One entry of that list has already missed as written: the Higgs mass window [129, 189] GeV against the measured 125.20. Its lower edge is the stability bound, so this is the same tension as D_obs, seen eight years earlier.

## 6. What the project would study: eight work packages

Each package follows [`framework-core.md`](framework-core.md): literature first, a plan committed before any run, gates against printed numbers.

| | question | instrument | gates and reading fixed in its plan | output |
|---|---|---|---|---|
| **P1** | Who must live in the desert, and what does each transfer? | reading; arithmetic | every row of section 4 has a source or a computed value. Still to read: the status of keV sterile-neutrino dark matter, the bounds on heavy neutral leptons, global fits of the scalar singlet after LZ, the scalaron's coupling to the Higgs | ledger v1 |
| **P2** | Does the engine reproduce the printed transfers? | `seed.rgegpu` extended by a scalar singlet (λ_hS, λ_S), right-handed neutrinos (y_ν) and a jump δλ, each switched on at its mass | reproduce (a) Khan and Rakshit table 2: M_S 795 GeV, κ 0.239, λ_S 0.389 gives λ(M_Pl) = 0; M_S 620, κ 0.185, λ_S 1 gives −0.0029; (b) GAMBIT 2017 §4.4: λ_hS 0.5, m_S 1.3 TeV gives a smallest λ of +0.052 near 1.4 × 10⁹ GeV; (c) Elias-Miró et al. 2011: stability lost at M_N ≈ 10¹⁴ GeV for m_ν 0.05 eV. If a gate fails, nothing is read | a validated instrument |
| **P3** | How much of each resident fits in the budget? | P2 on a grid of mass and coupling | the contours D = ± B (today and with α_s to ± 0.0001) and D = D_obs, as shifts of m_t(m_t) | the map of the desert |
| **P4** | Is there a dark-matter particle that is allowed, is all of dark matter, and fills the meter? | P3 with the relic-density line and the LZ limit read from the paper's curve | yes or no, with the factor by which it is excluded or allowed | one statement; a row or a negative |
| **P5** | Can neutrino masses and the matter surplus live in an empty desert, and what does that predict? | reading; P3 for the seesaw | the seesaw window allowed by ledger 1 and by ledger 2; the νMSM's predictions with today's status. Candidate sealed row E15: lightest neutrino below 10⁻⁵ eV, hence Σm ≈ 59 meV (normal ordering) or 99 meV (inverted) (arithmetic, mass splittings from memory); m_ββ 1.3 to 3.4 meV or 13 to 50 meV; no WIMP, no axion, no proton decay; singlet leptons at SHiP | E15, exclusive with E8 (Σm 66 to 84 meV) and E12 (an axion) |
| **P6** | What do inflation and the Planck end do to the meter? | reading; P2 with a jump | the size of the jump each inflation row implies; the shift of E14 when the condition is placed at 2.4 × 10¹⁸ instead of 1.22 × 10¹⁹ GeV (iteration 140: 0.02 GeV, 0.07 B) | conditions for S5 |
| **P7** | What does the top mass say about the desert, before and after a threshold scan? | P2, the four-loop chain of iteration 164 | D_obs with its full budget for each top-mass definition; the forecast of section 3, computed | the meter, registered before W1 |
| **P8** | In bits, which camp do the sealed rows favour if their numbers land? | the rule of iteration 155, counting **every** number of a chosen row, also those in tension | best and worst case for H_D (E14, E15, and E13 or E10) and for H_O (E12, E8) | two net-bit totals |

**Direct measurement of λ.** HL-LHC projects the trilinear coupling to −26% / +29% and can exclude the Standard Model value only for κ₃ above 1.7 or below 0.5 (ATLAS and CMS 2025). One budget is 1.5% of λ. So the direct measurement can close only the grossest loophole (a low-mass singlet whose mixing changes the quartic "of order 100%", Lebedev 2012); it cannot certify the desert. It is recorded as watch item W6 and is not a work package.

## 7. Rules fixed now

- **No rescue.** If a threshold scan misses E14 and no resident has been found, that counts against "criticality and an empty desert" together. An unseen jump δλ may not be invoked afterwards: it is free, it does not decouple, and it would make the condition unfalsifiable.
- **The sum rule.** If a resident is found and its coupling to the Higgs is measured, its transfer D_i is computed with the instrument of P2 and E14 is corrected by exactly that amount. The test of criticality then reads λ_SM(M_Pl) + Σ D_i(found) = 0 within the budget. No other correction is allowed.
- **One convention.** V = λ|H|⁴ and ½ λ_hS S²|H|² throughout; every formula taken from a paper is converted and the conversion is shown.
- **Rows are added, never changed.** E1 and E14 stay as sealed.

## 8. What the project can and cannot decide

- **It cannot prove the desert empty.** A decoupled threshold leaves no trace below its mass, and Planck-scale operators are out of reach.
- **It can falsify the desert, resident by resident.** An axion signal, a WIMP signal, proton decay or a seesaw scale above about 7 × 10¹³ GeV each end H_D or move the meter by a computed amount.
- **It can corroborate the desert in one way only:** a sharp number that only an empty desert explains. E14 is that number (7.6 bits if the scan lands on it). The unification of the gauge couplings was the other candidate and it fails in the Standard Model alone (77σ, iteration 118), so H_D comes with no grand unification and no proton decay.
- **It turns a miss into a measurement.** If E14 misses, D_obs says how much is in the desert and of which sign.
- **It does not explain v/M_Pl.** Ledger 2 only states which residents keep the question from getting worse.

## 9. Order, cost and limits

- **Order.** P2 first (everything else stands on it), then P3 and P7 (pure computing), then P4, P5, P6 (reading plus the map), then P8. P1 runs alongside.
- **Cost.** The grids are small (about 10⁵ runs each); the graphics card is needed only for Monte Carlo over the inputs. The effort is in reading and in the three gates.
- **Limits of this charter.**
  - The papers were read by agents from the arXiv HTML; four were read as abstracts or in part (iter-165.md marks them).
  - The transfers of section 4 are leading-logarithm arithmetic. The full running gives more: the same Khan and Rakshit point is 0.0067 by this arithmetic and about 0.011 in their table.
  - The LZ comparison scales the limit with the mass from its value at 40 GeV.
  - Most of the physics here is prior art. What is the project's own is the framing as one budget, the meter, the two rules of section 7, and the placing of the sealed rows in two camps.
  - One analyst.
