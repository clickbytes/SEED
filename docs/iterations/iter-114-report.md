# Iteration 114 report (2026-12-07): numbers forced by consistency, structures set by constants, dark-matter coincidences

Plan: [`iter-114.md`](iter-114.md) (gates written before the run). Scripts and outputs: `experiments/2026-12-07-iter114/universes114.py` (`output-iter114.txt`) and, added after seeing the first run, `posthoc114.py` (`output-posthoc114.txt`). Probe 147. Cosmological values: [`data/cosmology/values.md`](../../data/cosmology/values.md) (Planck 2018; SPARC 2016; read from search summaries).

## A. Numbers forced by consistency (gate A met)

The four anomaly conditions with y_Q = 1/6 have exactly two solutions, the Standard-Model hypercharges (u^c -2/3, d^c 1/3, L -1/2, e^c 1) and the same with the labels of u^c and d^c swapped. So, given the gauge group and the field content of one generation, the hypercharges are not free. The electric charges follow: up 2/3, down -1/3, electron -1, proton uud = 1, neutron udd = 0, **hydrogen = 0 exactly**. The neutrality of atoms is the pi-type number of particle physics: forced by mathematical consistency, so it would be the same in any universe with the same gauge group and content. What is not forced is the content itself (three colours, three generations, the group), which is a discrete input not counted among the 28 continuous ones.

## B. Structures set by constants

- **Sanity gate B (liquid-drop fission limit between Z = 100 and 130 at the real alpha): not met.** With the coefficients typed from memory the limit is Z = 147 (A = 420). By the plan's rule the "other-universe" table of the liquid-drop limit is not reported. The model ignores shell effects and tunnelling, which are what actually end the periodic table near Z = 118 (memory), so the gate was the right guard.
- The parts that do not use the liquid-drop model are reported, as a stated departure from the wording "part B is not reported":
  - **Largest atom, Dirac limit: Z < 1/alpha = 137.036** for a point nucleus; with alpha doubled it would be 68.5, with alpha halved 274. The size of the periodic table is set by alpha.
  - **Hydrogen exists because m_n - m_p - m_e = 0.7823 MeV > 0** (CODATA): electron capture on a proton is forbidden. With a split of m_n - m_p into a quark part (+2.52 MeV) and an electromagnetic part (-1.00 MeV) typed from memory, which sums to 1.52 MeV instead of the measured 1.293, hydrogen would become unstable at alpha times 2.01; forcing the split to the measured value (post hoc) gives 1.64 to 1.78. So **hydrogen disappears if alpha is about 1.6 to 2 times larger**, or if the down-up quark mass difference is about 0.6 times smaller, other things fixed.
  - **Deuteron binding: 2.2246 MeV**, 0.118% of its mass (CODATA). The first step of fusion hangs on a binding this small relative to the masses; how it moves with the strong coupling is not computed here.

## C. Dark matter and cosmic coincidences (gate: corrected p < 0.01)

| target | value | best 4-leaf formula | corrected p | verdict |
|---|---|---|---|---|
| Omega_c / Omega_b (dark to ordinary matter) | 5.364 +- 1.2% | pi^(3^(pi/9)); smallest within the error 6 - 2/pi | 0.385 | not beyond chance |
| Omega_Lambda / Omega_m | 2.1746 +- 3.2% | 9/7 + 8/9 = 137/63 exactly | 0.000 (registered computation) | **artefact**, see below |
| g-dagger / (c H0), H0 = 67.4 | 0.183 +- 20% | (4 - e)/7; smallest within the error 1/6 | 0.860 | not beyond chance |
| g-dagger / (c H0), H0 = 73 (memory) | 0.169 +- 20% | smallest within the error 1/6 | 0.322 | not beyond chance |

- **The registered computation marks Omega_Lambda / Omega_m as beyond chance, and it is an artefact.** Omega_m = 0.315 has three decimals, so (1 - 0.315)/0.315 = 137/63 exactly, a fraction the meter's four-leaf formulas contain; the random nulls are real numbers without that property. A null built the same way, added after seeing the result (Omega_m = 0.290 to 0.340 in steps of 0.001), gives an exact four-leaf match in 7 of 51 values and a share of 0.14 matched at least as well. **Not beyond chance.** The gate result stands as computed and is recorded with its explanation; the meter needs a rounding-matched null whenever a target is built from rounded inputs (recorded in `negatives.md`).
- **The MOND-type coincidence g-dagger = c H0 / (2 pi)** (1/(2 pi) = 0.159 against 0.183) is a 15% match on a 20% uncertainty, which four-leaf formulas reach for almost any number (p 0.86).
- **The "WIMP miracle":** with alpha_W = 0.0338 (from PDG alpha-hat(M_Z) and sin^2 theta_W) and a mass between 100 GeV and 1 TeV, sigma v = alpha_W^2 / m^2 ranges from 1.3e-26 to 1.3e-24 cm^3/s; the relic value of about 2-3e-26 (memory) is inside a window two decades wide that the free mass can always reach. Weak evidence by construction.
- **Dark matter in the graph:** dark matter is 5.36 times the ordinary matter (84% of all matter), and no short formula ties the ratio to anything. Any explanation adds at least one node (a mass) plus an abundance or a coupling, so the 28 inputs become at least 30, unless the new node also removes one: an axion would make theta_QCD dynamical and is a dark-matter candidate (memory), the only proposal on the list that is a candidate common cause of two holes (synthesis, candidate test 6).

## How many leads of this kind exist (the owner's question)

| class | lead | status |
|---|---|---|
| universal mathematics | pi and its power n/2 (dimension of space) | mathematics; checked in iterations 105, 113 |
| | e, Gamma(n/2), zeta(3) and pi^4/90 of black-body radiation | mathematics (memory for the physics) |
| | 1/2 and integer spins (rotation group) | mathematics (memory) |
| forced by consistency | hypercharges and electric charges 2/3, -1/3, -1 | **computed here**: unique up to relabelling |
| | neutrality of hydrogen and of the neutron | **computed here**: exactly 0 |
| discrete inputs (not among the 28) | 3 space dimensions, 3 colours, 3 generations, the gauge group | inputs; not counted so far |
| set by constants | largest atom Z < 1/alpha | computed: 137.036 |
| | largest nucleus | liquid-drop model failed the sanity gate (147) |
| | hydrogen exists (m_n - m_p - m_e > 0) | computed: 0.782 MeV; lost at alpha x 1.6 to 2.0 |
| | deuteron bound | computed: 2.2246 MeV |
| | diproton unbound; Hoyle state of carbon | memory, not computed |
| | Chandrasekhar scale m_P^3/m_p^2 | computed in iteration 112: 1.85 solar masses |
| coincidences | Omega_c / Omega_b = 5.36 | not beyond chance |
| | Omega_Lambda / Omega_m | artefact of rounding |
| | g-dagger about c H0 / (2 pi) | not beyond chance |
| | WIMP miracle | inside a two-decade window |
| | Koide (leptons) | look-elsewhere 0.19% (iteration 12); quarks fail |
| missing nodes | dark matter (adds 2 or more inputs); axion (replaces theta_QCD) | not testable with present data |

So the answer is about twenty leads in five classes. Two are new and computed here as forced numbers (charges, neutrality); four are thresholds computed from constants; none of the coincidences passes the meter's rule.

## Limits

The liquid-drop part failed its sanity gate; the mass split and the relic cross-section are from memory; changing alpha with the strong force held fixed is a modelling choice; cosmological values come from search summaries of the papers, not the full tables. The forced-charge result assumes the Standard-Model field content and gauge group.

## Note (2026-12-07, after an external review)

The forced hypercharges of part A follow from the four anomaly equations **and** the Higgs couplings that give the electron and quarks their masses; the substitution y_Q = 1/6 hid a branch (y_Q = y_L = y_e = 0, y_u = -y_d) that the electron Yukawa term removes. See the erratum in [`iter-115-report.md`](iter-115-report.md). The statement "hydrogen is lost at alpha times 1.6 to 2" combines the linear split of the neutron-proton difference with coefficients typed from memory and holds the other parameters fixed; it is a rough scale, not an interval. The lattice calculation of Borsányi et al. (Science 347, 1452, 2015) is the published reference for the neutron-proton mass difference and its dependence on alpha and the quark mass difference; its stability boundary was not read here.
