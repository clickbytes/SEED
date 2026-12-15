# Where uncertainty comes from: a checklist for every result

Written 2026-12-07 after the owner asked how long the list of possible uncertainties is ("measurement errors; functions that are simplifications; something in the world that may be a sinusoid for a while, a hyperbola"). The list below is the working answer: nine kinds, each with the question to ask of a result. It is not closed (an unknown source cannot be listed), but in practice only the lines comparable to the effect under test matter.

| kind | what it is | question to ask | example in this repository |
|---|---|---|---|
| 1 measurement | statistical error, systematic error of the apparatus, calibration | is the quoted error the total, or only the statistical part? | the top mass 172.57 ± 0.29 GeV |
| 2 definition | the same name for different quantities | which definition does the formula need, and which one was measured? | Monte Carlo against pole top mass, about 0.5 GeV apart (iteration 140) |
| 3 truncation of theory | finite number of loops, linear fits, non-perturbative effects left out | how large is the first term that was dropped? | tree-level scaling of the matching was biased by 0.16 GeV (iteration 146) |
| 4 choice of model | which particles exist between the scales; where "the Planck scale" is | does the result survive a nearby model? | full against reduced Planck mass: 0.02 GeV (iteration 140) |
| 5 convention | units, normalisation, renormalisation scheme | does the number change if the convention changes? | Koide holds for pole masses and fails for running masses (lead 31) |
| 6 variation of constants | drift in time, oscillation, variation in space, dependence on surroundings | are the bounds on variation smaller than the effect? | bounds on the drift of α are of order 1e-8 (Oklo) and 1e-18 per year (atomic clocks); values from memory, not read at the source; far below every effect tested here |
| 7 our position | we observe from one place and time, in a universe that allows observers | would the result look different to an observer elsewhere? | the "other universes" branch (review 128) |
| 8 analysis choices | priors, thresholds, the number of tries | was the threshold fixed before the value was seen? how many forms were tried? | the post hoc gate of iteration 145, stated as such |
| 9 code | errors in the implementation | is there a control that the code must pass before the result is read? | the sign error caught by gate L-G0 (iteration 140) |
| 10 disagreement between measurements | two methods of measuring the same input disagree beyond their errors; the average hides it | does the result change if one side of the disagreement is used instead of the average? | neutron lifetime, beam against bottle, about 4 to 5σ; the Hubble constant; n_s from Planck against Planck + ACT (review 154, section 6) |

## The concrete budget of one result (lead 43, iteration 146)

| source | kind | effect on the critical top mass (GeV) |
|---|---|---:|
| top-mass measurement | 1 | 0.29 to 0.7 |
| Monte Carlo against pole mass | 2 | 0.5 |
| α_s | 1 | 0.36 |
| non-perturbative relation | 3 | 0.3 |
| matching of λ and y_t | 3 | 0.11 |
| Higgs mass | 1 | 0.05 |
| full against reduced Planck mass | 4 | 0.02 |
| W mass | 1 | 0.001 |
| variation of constants in time | 6 | negligible |

About ten lines, four of which matter. Professional budgets of the same kind have ten to thirty.

## The catch: shapes cannot be listed

The list of possible shapes (a sinusoid, a hyperbola, an exponential, a sum of these) has no end. If the shape is chosen after the data are seen, some shape always fits. This is why every test in this repository fixes the family of functions before looking at the numbers, and why its nulls are built in the same way as the target: the null answers "how often would a shape from this family fit random numbers as well?".

## Addendum, 2026-12-15 (imported run)
Two more worked examples of the checklist: (a) kinds 1 and 2 together, the K22c tangency verdict for a free transition scale (1 dof) depends on how the top-mass measurement is read: chi2 30.6 (direct Mt 172.57 ± 0.29 read as the pole mass, alpha_s fixed), 12.6 (alpha_s nuisance), 7.9 and 5.8 (with 0.5 GeV of definition uncertainty), 4.3 and 3.5 (cross-section pole mass 172.4 ± 0.7), see [modular-flavour-phase3.md](modular-flavour-phase3.md), section 4; (b) kind 4, the null window of a post hoc hint: the one-factor GUT relation has p between 0.15% and 10% depending on the width of the null window (factor 1.5 to 30), so the window must be fixed before the data.
