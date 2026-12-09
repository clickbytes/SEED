# Proposal: a row that tests world B on its own

Proposed 2026-12-09 (no iteration, nothing run; the lab run of 2026-12-09, second round). **This is a proposal, not a sealed row.** Sealing is the author's; nothing in [predictions.md](predictions.md) is changed.

## The prediction written before the work

Committed on its own, before the reading below:

- A row for world B alone is a joint outcome, not one number: the top mass at the critical value of E1/E14 (which excludes C) together with a lightest neutrino clearly above the νMSM bound, read as Σm_ν beyond E15's kill line in normal ordering (which excludes A). B predicts no point value of its own; the row says what B allows and A and C forbid.
- E8 does not conflict with B as a whole: its lightest heavy neutrino, 1.5e13 to 6.5e13 GeV, straddles B's bound, so only its lower part (below about 3e13 GeV) fits B; its Σm of 66 to 84 meV is the kind of spectrum that would mark B.
- Leptogenesis gives B a window (thermal leptogenesis above about 10⁹ GeV, B's bound below 10^13.5 GeV), not a measurable number.

## Terms and the numbers used

All from the records; anything else is marked.

- **Worlds** ([sealed-rows-map.md](sealed-rows-map.md)): A, the desert literally empty (the νMSM, Higgs inflation); B, empty by the meter, |D| < B = 0.0019, with a seesaw below about 10^13.5 GeV; C, populated (SMASH, AVED's V2).
- **The meter's seesaw window** (DESSERT `studies/P5-neutrinos/REPORT.md` §2): for m_ν = 0.0502 eV, heavy neutrinos move the meter beyond the budget above M_N = 10^13.79 GeV for one and 10^13.48 GeV for three degenerate ones. In GeV: 6.2 × 10¹³ and 3.0 × 10¹³ (my arithmetic). This repository's own ledger agrees to 0.04 decades: "−1 B at 6.8 × 10¹³" for one neutrino at m_ν 0.05 eV ([desert-project.md](desert-project.md), section 3).
- **The critical top mass**: E1, pole mass 170.97 ± 0.48 GeV; E14, m_t(m_t) = 161.44 ± 0.29 GeV ([predictions.md](predictions.md)). E1, E2, E5 and E14 are one test of empty (A or B) against populated (C) ([sealed-rows-map.md](sealed-rows-map.md)).
- **World A's light neutrinos**: E15 (DESSERT `sealed/E15.md`): normal ordering Σm_ν = 0.0589 eV (68 %: 0.0587 to 0.0592), m_ββ 1.5 to 3.7 meV; inverted Σm_ν = 0.0996 eV, m_ββ 18 to 49 meV. Its kill line: "a measured Σm_ν beyond 3σ of 0.0589 eV once the ordering is normal".
- **Today's bound**: Σm_ν < 0.064 eV at 95 % in ΛCDM (DESI DR2 + CMB, read at L1 in `sealed/E15.md`); 0.163 eV with evolving dark energy (outcome line of E6 and E7, iteration 151).
- **Leptogenesis**: thermal leptogenesis needs the lightest heavy neutrino "above 5 × 10⁸ to 2 × 10⁹ GeV" and its transfer is "0 unless above 4 × 10¹³ GeV" ([desert-project.md](desert-project.md), section 3).

## Why no sealed row tests B alone

B differs from A in one place: the light neutrinos. The νMSM fixes the lightest active neutrino below 10⁻⁵ eV (E15's premise); B's seesaw leaves it free. B differs from C in one place: the meter. A critical top mass means |D| < B; a populated desert moves the meter. No single measurement sees both places, so a row for B must be **joint**. And B, being the freer world, forbids nothing that A allows in the neutrino sector: a lightest neutrino near zero is allowed in B too. So the row can single B out, but it cannot kill B without also killing A.

## The proposed row

| id | lead | prediction | now measured | what decides it | kills it |
|---|---|---|---|---|---|
| (the author's number) | world B: an empty desert by the meter with a seesaw below about 10^13.5 GeV (DESSERT P5 §2) | **both at once**: (i) the top mass at the critical value, pole 170.97 ± 0.48 GeV (E1) or m_t(m_t) = 161.44 ± 0.29 GeV (E14); (ii) a lightest neutrino above the νMSM's bound, read as Σm_ν beyond 3σ above 0.0589 eV with the ordering normal (E15's own kill line), or beyond 3σ above 0.0996 eV with the ordering inverted; or m_ββ above 3.7 meV (normal) or above 49 meV (inverted). A forbids (ii) (E15); C forbids (i) (W1, [sealed-rows-map.md](sealed-rows-map.md)) | (i): T = 2.12 against the Monte Carlo mass (E1); (ii): Σm_ν < 0.064 eV in ΛCDM leaves only 5 meV above A's normal line (E15) | a threshold scan of top pairs (E1, E14); a cosmological Σm_ν with an error near 0.01 eV and the ordering (JUNO, DUNE), as E15 | (i) failing kills A and B together, not B alone. (ii) failing does not kill B: it leaves A and B unseparated. **The row singles B out; it has no kill line of its own** |

### What each outcome reads

| top mass | Σm_ν (normal ordering) | world read |
|---|---|---|
| critical (E1, E14 hold) | at 0.0589 eV (E15 holds) | A or B, not separated |
| critical | beyond 3σ above 0.0589 eV | **B alone** (this row) |
| not critical (E1 killed) | either | C, or FOUNDATION is wrong |

### Two conditions that come with it [reading]

1. **Dark energy.** With an error near 0.01 eV, "beyond 3σ above 0.0589 eV" means above about 0.089 eV (my arithmetic). That is above DESI's ΛCDM bound (0.064 eV). So, with today's cosmology, B's signature exists only if dark energy evolves (bound 0.163 eV), the same condition that already hangs over E6, E7 and E8 (their outcome lines). A softer threshold, "Σm_ν above about 0.07 eV kills world A" (`physics/ALIGNMENT.md` §2 item 6 of clickbytes/clickbytes, quoted in the lab's tree, node W3), would need the error to be near 0.004 eV to be a 3σ reading [my arithmetic; the error of a future survey is a pointer, not a record].
2. **The axion.** C's other mark is the axion at 50 to 200 μeV (E12). A null search there does not kill C (E12's outcome line: the window is soft, a later estimate gives 26.2 ± 3.4 μeV), so the row does not use it.

## Does E8 conflict with B?

E8 (Okada et al. 2021, modular leptogenesis): normal ordering, Σm 66 to 84 meV (60 to 84 in all), lightest heavy neutrino 1.5 × 10¹³ to 6.5 × 10¹³ GeV; the outcome line of iteration 160 adds a heaviest neutrino of at least 2.6 × 10¹³ GeV.

- **Not as a whole.** The lightest heavy neutrino's window straddles B's bound. Split against P5 §2 [reading: P5's thresholds assume each heavy neutrino carries the Yukawa of m_ν = 0.0502 eV and that the transfer grows with the mass; E8's Yukawa matrix is not that]:
  - 1.5 × 10¹³ to 3.0 × 10¹³ GeV: compatible with B if the two heavier neutrinos stay below their thresholds; E8's row does not give their masses, so this is open. At 1.5 × 10¹³ GeV this repository's ledger gives −0.05 B for one neutrino ([desert-project.md](desert-project.md)).
  - 3.0 × 10¹³ to 6.2 × 10¹³ GeV: all three heavy neutrinos above the three-degenerate threshold, so the meter is likely beyond the budget: C-like.
  - 6.2 × 10¹³ to 6.5 × 10¹³ GeV: the lightest alone is above the one-neutrino threshold: beyond B.
- **Its light spectrum is B's mark.** Σm 66 to 84 meV in normal ordering is above A's 0.0589 eV and exclusive with E15 "to within about 1 meV" (`sealed/E15.md`). So E8 in its lower heavy window, with a critical top, is one concrete realisation of world B. The outcome line of iteration 160 adds that E8's heavy neutrinos lower E1's top mass by at least 0.02 to 0.40 GeV: within E1's ± 0.48, but not zero.
- **Leptogenesis in B.** B allows the heavy neutrino between the thermal-leptogenesis floor (5 × 10⁸ to 2 × 10⁹ GeV) and about 10^13.5 GeV; nothing in that window is measured at low energy, so it gives B a window, not a row. E8's leptogenesis sits at the top end of that window and needs reheating above about 10¹³ GeV (iteration 160: excluded with E9, marginal with E10, exclusive with E12). A's inflation (Higgs inflation, E10) is marginal for it; B does not fix its inflation [reading].

## How the prediction fared

- The row is a joint outcome with no point value of its own: **held**, with a sharper limit than written: the row has no kill line of its own (B allows everything A allows in the neutrino sector).
- E8 does not conflict with B as a whole; only its lower window fits: **held**. The split is finer than predicted: the window holds three parts (fits B if the heavier two stay low; likely beyond B; beyond B on the lightest alone).
- Leptogenesis gives a window, not a number: **held**.
- Not foreseen: with today's ΛCDM bound on Σm_ν the row's neutrino leg is reachable only if dark energy evolves, as for E6 to E8.

## What is left for the author

1. Seal or reject the row; give it a number (E16 is free in this repository; DESSERT holds E15).
2. A computation P5 did not do [reading]: the meter's bound on M_N as a function of the lightest neutrino mass. If quasi-degenerate light neutrinos (allowed by the evolving-dark-energy bound) pushed the bound below the leptogenesis floor, B with thermal leptogenesis would have a kill line of its own.
3. E8's heavier two neutrino masses from its source (arXiv 2105.14292) [memory, to check], to place E8 in or out of B.
