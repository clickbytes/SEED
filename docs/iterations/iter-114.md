# Iteration 114 plan (2026-12-07): numbers forced by consistency, structures set by constants, and dark-matter coincidences

Owner's clues (paraphrased from Polish): how many leads like "pi is the same in every universe" are there; nuclei could be different in every universe and form bigger atoms; what about dark matter. Three parts, each with its rule written before the run.

## A. Numbers forced by consistency (the pi-like class in particle physics)

Hypercharges of one Standard-Model generation (left-handed Weyl fields Q, u^c, d^c, L, e^c with multiplicities 6, 3, 3, 2, 1) must cancel four gauge anomalies: SU(3)^2 U(1), SU(2)^2 U(1), gravitational U(1), U(1)^3. Solve the four equations symbolically (sympy) for the five unknowns with the normalisation y_Q = 1/6.
**Gate A:** the known hypercharges (1/6, -2/3, 1/3, -1/2, 1) are a solution; report every other solution. Then compute the electric charges Q = T3 + Y and the charge of the proton (uud) and hydrogen. Expectation: the solution is unique up to swapping the labels of u^c and d^c, so the ratios of electric charges (2/3, -1/3, -1) and the neutrality of hydrogen are forced by consistency, not chosen.

## B. Structures set by constants ("other universes" by changing alpha)

- Largest atom (point-nucleus Dirac limit): Z < 1/alpha.
- Largest nucleus: liquid-drop fissility limit Z^2/A < 2 a_S / a_C along the beta-stability line Z = A / (2 + (a_C / (2 a_A)) A^(2/3)), with semi-empirical coefficients typed from memory (a_S 18.3, a_C 0.714, a_A 23.2 MeV); a_C scales with alpha.
- **Sanity gate B:** at the real alpha the liquid-drop limit lies between Z = 100 and 130; if not, part B is not reported.
- Then both limits for alpha multiplied by 0.5, 1, 2, 3.
- Hydrogen: Q = m_n - m_p - m_e from CODATA (electron capture on the proton is forbidden while Q > 0). Deuteron binding m_p + m_n - m_d from CODATA. Then a linear split of m_n - m_p into a quark-mass part (+2.52 MeV) and an electromagnetic part (-1.00 MeV), from memory of a lattice computation: the alpha factor at which hydrogen would become unstable.

## C. Dark matter and cosmic coincidences with the numerology meter

Targets (data/cosmology/values.md): Omega_c / Omega_b = 0.1200 / 0.02237; Omega_Lambda / Omega_m with Omega_Lambda = 1 - Omega_m; g-dagger / (c H0) with H0 67.4 (and, flagged, 73). The meter of `seed.meter` at 4 leaves with 4,000 nulls each, relative uncertainties from the sources (20% for g-dagger).
**Gate C (the F003 rule):** a coincidence counts as beyond chance only if the corrected p < 0.01. Expectation written now: none of the three passes, because at precisions of 1-20% short formulas match almost any number.
Also computed, not gated: the "WIMP miracle" sigma v = alpha_W^2 / m^2 for m = 100 GeV to 1 TeV against the relic value of about 2-3e-26 cm^3/s (memory), and the range of sigma v this freedom spans.

## Count of leads of this kind

The report lists every lead of the classes "universal mathematical number" (pi type), "number forced by consistency", "structure set by constants" and "coincidence", with its status, so the owner's question "how many such leads are there" is answered by a table, not a guess.

## Limits written now

Part B uses a liquid-drop model and a linear mass split outside their tested range, so "other universe" numbers are indicative; changing alpha alone while holding the strong force fixed is a choice. Part C's sources were read from search summaries. Nothing here is a finding unless a gate is met.
