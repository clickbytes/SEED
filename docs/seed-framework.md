# The seed framework: what we look for, how it is scored, in what order

> The historical numerical scoring framework remains intact. For broader candidates, apply the full input/decoder accounting and distinct completion levels in [universal research](universal-research.md); do not silently change frozen gates.


Written 2026-12-07 at the owner's question "what framework should we set for searching for what we want?". It does not replace [`methodology.md`](methodology.md) (the hard rules, levels I to III, explore and confirm); it narrows them to the one question of the programme: **is there a short rule from which the free numbers of physics follow?** Everything here is drawn from what iterations 1 to 148 taught; nothing is new physics.

## 1. What counts as found

A seed candidate is a rule R that outputs k of the free numbers. It is **found** only when all three hold:

1. **Net gain in bits.** gain = (bits of the k numbers it reproduces, at their measured precision) − (bits needed to write R, its family and its parameters) − log2(number of rules tried in the same family, from `experiments/probes.md`). The gain must exceed 10 bits (p below about 1e-3 after the look-elsewhere charge), measured against a null built like the target.
2. **A sealed prediction that came true.** R named a number in [`predictions.md`](predictions.md) before it was measured, and the measurement agreed. This is the step an outside reader cannot discount.
3. **Robust to the uncertainty checklist.** The agreement survives the nine kinds of [`uncertainty-sources.md`](uncertainty-sources.md), above all definition (which mass), scheme (pole or running) and scale (where the rule holds and how the numbers run to it).

One or two of the three make a **lead**, never a finding. Level III of `methodology.md` also asks for a mechanism (section 3).

## 2. What to aim at (targets ranked by reach)

| tier | numbers | why |
|---|---|---|
| core | α, y_e, sin²θ_W, α_s, v/M_Pl | felt by 5 to 8 fields each ([`candidates-by-scale.md`](candidates-by-scale.md)); a rule for one of them reaches everything from molecules to stars |
| precise specialists | m_μ/m_e, m_τ/m_e, the CKM numbers | many bits each, so a rule can earn a large gain, but each is felt by one field |
| open specialists | the seven neutrino numbers, the six cosmological ones | few measured bits now; the place for sealed predictions (JUNO, DUNE, Hyper-K, surveys) |
| unknown scale | the Planck-scale boundary values (λ, β_λ, the bare mass) | not measured; reached only through the running, so they are tested through their low-energy consequences (lead 43) |

## 3. Where a rule may come from (classes by mechanism, cheapest to dearest)

| class | what it is | examples in the repository | status |
|---|---|---|---|
| M1 consistency | numbers forced by symmetry and anomaly cancellation | hypercharges, three colours (iterations 114, 115, 132) | done: fixes the structure, never the values (lead 33) |
| M2 dynamics without gravity | fixed points and flows of the Standard-Model couplings | unification (SEED-03), reduction of couplings | not supported (iterations 143, 145; Λ5 by citation) |
| M2g dynamics with gravity | fixed points induced by quantum gravity above the Planck scale (asymptotic safety) | outside: the Higgs mass 126 GeV predicted in 2009, the top mass and the top-bottom difference ([`review-149.md`](review-149.md) section 1) | **not tested here**; one published prediction came true; lead 43 is its low-energy reading; iteration 158 (by citation): one robust relation only (λ ≈ β_λ ≈ 0, rows E5 and E1); the hypercharge coupling and the bottom mass are fitted, and the top mass (171 to 182 GeV) is not converged and has no stated error |
| M3 boundary conditions | a condition at one scale, such as λ(M_Pl) = 0, taken without its reason | iterations 134, 140, 141, 144, 146 | one lives (lead 43, top mass 170.97 ± 0.48 GeV); the others are excluded or disfavoured; a condition that lives should be traced to M2g or M7 |
| M4 spectra and geometry | the numbers as eigenvalues of one operator, extra dimensions | lead 42 (the owner's spectral seed) | planned, not run (the owner's decision) |
| M5 selection | the numbers lie in a window that allows observers, or were selected by a process | anthropic windows (prior art), Weinberg's bound on the cosmological constant (1987), Smolin's cosmological natural selection | predicts distributions, tested by typicality (is the observed value typical in the window?): for the cosmological constant the published analyses find it typical or mildly low, depending on how observers are counted (review 149, step 2, closed by citation) |
| M7 relaxation in cosmological time | a field drives a parameter to a special value during the early universe | outside: the relaxion (v/M_Pl), the axion (θ_QCD), self-organised localisation (near-criticality) ([`review-149.md`](review-149.md) section 2) | **not tested here**; the only published class aimed at v/M_Pl; iteration 162 (by citation): v is an input (set by free parameters, one chosen to give 246 GeV) and the cutoff is at most about 10⁹ GeV, so v/M_Pl is not addressed |
| M6 pure numbers | formulas fitted to values with no mechanism | iterations up to 126 | closed by the stopping rule (no number of tries pays back); a relation that acquires a proposed mechanism leaves this class (Koide: Sumino's family symmetry) |

The class sets the price in section 1: M1 to M3, M2g and M7 come with a mechanism and few free choices, so their rules are cheap to write; M6 pays for every formula it tried. M1 was checked with gauge anomalies only; consistency with quantum gravity (the swampland conjectures) claims to bound values as well (review 149, section 5).

## 4. Three kinds of test, in order of strength

1. **Sealed prediction** (strongest): written in `predictions.md` before the measurement. Costs nothing to write and cannot be tuned.
2. **Registered test on known numbers**: plan, gates and null committed before the run; a planted control that the instrument must find; every try counted in `probes.md`.
3. **Description** (weakest): bookkeeping, figures, literature. It may suggest where to test and never counts as evidence.

## 5. The step, every time

literature first → plan with gates and kill condition, committed → instrument control (a planted case it must find) → null built like the target → run → record (probe row, report, `negatives.md` for every failure) → if the rule lives: a row in `predictions.md` → audit and tests → merge.

## 6. The scoreboard today (numbers from the records only)

| lead | class | best registered evidence | sealed prediction | state |
|---|---|---|---|---|
| 41 near-criticality (λ and β small at M_Pl) | M3 | p = 0.0012 and 0.00025 under two priors (about 10 to 12 bits, not blind; iteration 134) | — | lead; the strong form excluded at 4.4 σ (iteration 140) |
| 43 λ(M_Pl) = 0 | M3 | T = 2.12, 2.01, 1.68 against three top-mass definitions (iteration 146) | E1, E2: top pole mass 170.97 ± 0.48 GeV | lead, waiting for a top-threshold measurement |
| 31 Koide lepton triple | flavour symmetry (Sumino's proposed mechanism; was M6) | post hoc only (iteration 119) | E3: m_τ = 1776.969 MeV | lead; prior art from 1981 |
| several Planck conditions at once | M3 | p = 0.040 and 0.033, gate 0.01 not met (iteration 141) | — | inconclusive |
| one-seed integer family for nine masses | M6 | p = 0.434 (iteration 142) | — | not supported |
| gauge unification in the Standard Model | M2 | D_min 0.077, 6.9 times the supersymmetric control (iterations 143, 145) | — | not supported |
| candidate SEED-10 (λ = 0 at M_Pl + Higgs inflation + one modulus τ; review 154) | M3 + inflation + flavour symmetry | net −8.15 bits best case (iteration 155): does not pay for its choices | E1, E8, E10 | not a finding; only the sealed rows can make it one (+9.6 net if they land on centre) |
| 42 spectral seed | M4 | — | — | not run; its published relative is the modulus τ of modular flavour symmetry |
| outside: asymptotic safety (Shaposhnikov and Wetterich 2009) | M2g | — | Higgs mass 126 GeV, a few GeV error, written before the 2012 discovery: **came true** (0.59 σ, iteration 150; row E5) | the strongest outside candidate; at today's top mass it asks for 128.5 ± 1.6 GeV (T 1.7 to 2.1), the strain of lead 43 |
| outside: inflation, R² gravity (1981) and the Higgs as the inflaton (2007) | inflation; SEED-09 | — | the red tilt n_s, written in 1981, measured from 2013: **came true**; rows E9, E10 | strained at about 2σ by Planck + ACT 2025; r decides (lead 47, review 154) |
| outside: selection of the cosmological constant (Weinberg 1987, 1997) | M5 | — | positive and small, written before 1998: **came true** at its loose precision; row E11 | its probability depends on the measure |
| outside: modular flavour symmetry (Feruglio 2017 and later) | flavour symmetry | fits of the lepton sector from one modulus; one model also fixes the matter-antimatter asymmetry through leptogenesis (lead 46) | rows E6, E7, E8: ordering, δ, Σm | waiting for JUNO, DUNE, Hyper-K; all three need evolving dark energy or a looser bound on Σm |

No lead of this repository meets all three conditions of section 1. Outside, the 2009 Higgs-mass prediction of asymptotic safety met the second (a sealed prediction came true) and is the same condition as lead 43 seen from the Higgs mass; only a measurement of the top mass can move both. The outside rows were added after review 149 and are read from search summaries.

## 7. What this framework rules out

Searching more formulas on the same numbers (M6) without a mechanism; counting a fit without its number of tries; reading a threshold set after seeing the value as a registered result; calling a lead a finding before a sealed prediction came true.
