# Full analysis after iteration 120: every direction graded, and the programme that follows (2026-12-07)

Written on the owner's request for the fullest analysis in every direction, so that the next work goes the right way. It extends [`synthesis.md`](synthesis.md) (the map of what is measured) with a judgement on each direction. Tags as in the synthesis: **[measured]** a number in this repository with its iteration; **[new]** computed for this note (`experiments/2026-12-07-analysis120/`: descriptive or exact, none of them a gate); **[derived]** mathematics; **[memory]** textbook physics or literature typed from memory and not checked here; **[hypothesis]** untested. Nothing in this note is a finding.

## 0. The result in twelve lines

1. Three questions were mixed in this project and they have different answers. Do written **formulas** share structure: yes, all of it known physics, measured in one source. Do the **numbers** follow from fewer numbers: no relation survives except Koide's, and the data cannot support more. Is the **framework** forced: partly; the charges and the list of interactions are, the number of colours, of generations and of dimensions are not.
2. **Symmetry fixes the structure completely and the values not at all [new].** Of 45 ways two fermions could form a mass term, with or without the Higgs field, the gauge symmetry allows 3, and those are the three kinds of mass term that exist. Not one of the 20 numbers multiplying them is constrained.
3. **The search for formulas among the inputs is closed by information, not by computing power [new].** The 32 pure numbers hold 263 bits in total. Of the 30 that are measured, 24 cannot confirm a formula longer than one leaf and ten cannot confirm any. Each added leaf needs 43 times more precision. A larger GPU cannot change this.
4. **The failed replication on Wikipedia was a test with power 0.20 and 0.025 [new]**, so it neither confirmed nor contradicted F006 and F007; what it observed is at or above what the first source's rates predict.
5. **A second independent source exists [measured, iteration 121]:** the QUDT units vocabulary has 371 definitions holding an equation, a dimension for every defined quantity, and every glossed symbol dimensioned in 144 of them. On counts it is adequate for the replication of exchange symmetry and of the shared pieces, borderline for limit links and the power-law share, and useless for the pi census.
6. **Three colours are singled out by unification [new, derived]:** one generation fits a simple group only for three colours, by three independent counts. This is conditional on a hypothesis that fails on the side of the couplings by 77 sigma without new particles.
7. **Twenty flavour numbers are the price of three generations [new, derived]:** the count is 2(n^2 + 1), which is 4 for one generation and 20 for three.
8. What is certainly missing is known by name: the origin of neutrino mass (below about 6e14 GeV), dark matter, the excess of matter, quantum gravity (below 1.2e19 GeV). None is reachable by this repository's instruments.
9. Directions to stop: longer formulas, flavour numerology, cosmic coincidences, searches for a Lagrangian list.
10. Directions to run: one registered replication on QUDT; the scale sensitivity table; the exact count of how special the content of the Standard Model is.
11. After those three the numerical part of the project is finished, and what remains is a watch list of measurements with the predictions written now.
12. The chance that this method finds a new law is small and was always small. What it can deliver is a controlled measurement of known structure, a calibrated negative on numerology, and an exact map of what is forced.

## 1. Three questions, three kinds of evidence

| | Q1 formulas | Q2 numbers | Q3 framework |
|---|---|---|---|
| question | do written laws share structure beyond units | do the free inputs follow from fewer | is the content (group, charges, colours, generations, dimension) forced |
| evidence | counts on a corpus against a null | closure of a relation within its uncertainty, with look-elsewhere | exact mathematics (consistency conditions) |
| state | F005 to F008 in one source; F001 withdrawn, F004 negative | F003 negative to 6 leaves; Koide alone survives (0.14%); 33 inputs | charges forced; colours and generations not (it. 114, 115) |
| ceiling | a measurement of known structure that holds across sources | one relation confirmed by a later measurement | a list of what is forced and what is not |
| limited by | independent data | measurement precision | nothing but work |
| can this repository finish it | yes, now that a source exists | no: it can only wait for measurements | yes |

The early iterations treated all three as one search for a "seed". They separate cleanly, and the third is the only one whose answer does not depend on anyone else's data.

## 2. The ladder of necessity

Every number and structure sits on one of five rungs. Progress in physics has been an item moving down this ladder.

| rung | meaning | examples | measured or computed here |
|---|---|---|---|
| T0 | mathematics: the same in any universe | pi, e, the sphere's 2 pi^(n/2) / Gamma(n/2), the dimensions of group representations | F008; it. 105, 113 |
| T1 | forced by consistency once the framework is chosen | the charges 2/3, -1/3, -1; neutral atoms; which interactions exist; that one Higgs doublet gives mass to every fermion; conservation of baryon and lepton number at low energy | it. 114, 115; section 3.1 [new] |
| T2 | forced if a stated hypothesis holds | three colours (unification); m_tau (Koide); sin^2 theta_W = 3/8 at the unification scale [memory]; the Higgs mass from a self-coupling that vanishes at the Planck scale [memory] | it. 104, 116, 119; section 3.4 [new] |
| T3 | free continuous inputs | the 33 numbers | it. 106, 116, 118 |
| T4 | free discrete content and history | the gauge group, the number of generations, the dimension of space, the initial conditions | it. 115 |

Moves down the ladder in the past [memory]: the Rydberg constant (from alpha and the electron mass), the Stefan-Boltzmann constant, the masses of the W and Z, the proton mass (from the strong coupling, by lattice computation), the hundred atomic weights. Each move had the same form: a structure was found first (quantum mechanics, the electroweak theory) and the number followed. The one famous case where arithmetic on the numbers came first, Balmer's formula, had a series of many lines behind it. The 33 inputs have no series: they are single numbers, apart from the three generations.

## 3. Numbers computed for this note

### 3.1 What the symmetry allows [new, exact; `structure.py`, part A]

Field-content types that are Lorentz scalars without derivatives, built from the five fermion multiplets of one generation and the Higgs doublet. "Allowed" means that a gauge singlet exists.

| dimension | kind | candidates | allowed | of which violate baryon or lepton number |
|---|---|---|---|---|
| 3 | fermion mass term | 15 | 0 | 0 |
| 4 | two fermions and the Higgs field | 30 | 3 | 0 |
| 5 | two fermions, two Higgs fields | 45 | 1 | 1 (lepton number, by 2) |
| 6 | four fermions | 190 | 22 | 4 (baryon and lepton number, by 1 each) |

Reading:
- **No fermion can have a mass without the Higgs field (0 of 15), and exactly three couplings to it are allowed (3 of 30).** They are the up-type, down-type and charged-lepton mass terms. Nature has all three and no other. Stating which of the 45 exist costs 45 bits without the symmetry and none with it.
- **Baryon and lepton number are not assumed; they come out.** Every allowed term up to dimension 4 conserves both. The lowest term that breaks lepton number is at dimension 5 and is unique; the lowest that break baryon number are four, at dimension 6.
- **The ordering by dimension matches what is seen [memory].** The unique dimension-5 term gives neutrinos a small mass, and neutrino mass is the one effect beyond the Standard Model seen in the laboratory. The dimension-6 terms would make the proton decay; it has not been seen (lifetime above about 1e34 years), which pushes their scale above about 1e15 GeV.
- With a neutrino singlet added, a bare mass term for it is allowed at dimension 3 (1 of 21): a parameter of positive dimension, the kind iteration 118 found to be the extreme ones.
- **One Higgs doublet is enough for every number of colours [derived, part B].** In the anomaly-free solution of iteration 115 the hypercharge that the up-type term needs, 1/2, is the one the down-type and lepton terms need, for all N. The mechanism of mass is on rung T1 as well.
- **The values are untouched.** The three allowed terms carry 13 of the 20 flavour numbers, and their neutrino counterparts the other 7. Symmetry says the terms exist; it says nothing about their size.

This is the sharpest statement the project can make about a "seed". The generating rule exists and is known: a symmetry group, a list of fields, and every allowed term of lowest dimension. It generates the whole structure. It does not generate the numbers.

### 3.2 The evidence budget of the inputs [new; `budget.py`]

The numerology meter's behaviour on random targets converts precision into formula length. The median best error is 0.92, 1.9e-2, 6.1e-4 for 1, 2, 3 leaves [new] and 8.6e-6, 2.4e-7, 4.7e-9 for 4, 5, 6 [measured, it. 107]. A match by a formula of K leaves is below 5% by chance only if the target is known better than:

| leaves K | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| relative uncertainty below | 2.3e-2 | 4.6e-4 | 1.5e-5 | 2.1e-7 | 5.9e-9 | 1.2e-10 | 2.7e-12 (extrapolated) | 6.3e-14 (extrapolated) |

The model reproduces the chance fractions measured in iteration 107 (0.21 against 0.18, 0.08 against 0.12, 0.99 against 0.98, 0.04 against 0.04). Each further leaf needs 43 times the precision (5.4 bits).

The 32 pure numbers (33 inputs less the mass used as the unit):

| longest formula confirmable | count | which |
|---|---|---|
| 5 leaves | 1 | alpha (1.6e-10) |
| 4 leaves | 1 | m_mu / m_e (2.2e-8) |
| 3 leaves | 2 | the electron's coupling to the Higgs field (2.5e-7, limited by the Fermi constant); v / M_Planck (1.1e-5, limited by G) |
| 2 leaves | 2 | m_tau / m_e (6.8e-5); sin^2 theta_W (1.7e-4) |
| 1 leaf | 14 | the Higgs mass; the top, bottom and charm masses; three numbers of quark mixing; alpha_s; the larger neutrino splitting; four cosmological numbers; the cosmological term |
| none | 10 | the up, down and strange masses; one angle of quark mixing; the smaller neutrino splitting; all four numbers of lepton mixing; the optical depth |
| not measured | 2 | theta_QCD (a bound); the lightest neutrino mass |

Total: 263 bits. The flavour sector beyond the electron holds 125 bits over 18 numbers; quark masses and quark mixing 71 bits over 10 numbers, 7 bits each.

Reading:
- **The numbers known best are not inputs.** The 22 ratios known to 1e-9 (mass ratios of nuclei, magnetic moments) are outputs of the strong force, which no formula of this kind is expected to give; they were searched to 5 and 6 leaves without a match (F003, it. 107).
- **For 24 of the 30 measured inputs the longest testable statement is "this number is one small integer, pi or e".** None is.
- **A seventh leaf is out of reach of precision, not of hardware.** It needs 2.7e-12; alpha is a factor 60 short of that and nothing else is near.
- **Flavour models cannot be tested by the masses.** A scheme that writes each mass as an integer power of 0.22 times a coefficient "of order one" [memory: the usual form of such models] fits any nine numbers, because every number lies within a factor 2.1 of some power of 0.22 [derived]. With 7 bits per quark number nothing sharper is available.
- **One relation has room to be tested: Koide's.** It predicts m_tau = 1776.9690 MeV from the electron and muon masses with negligible uncertainty of its own; CODATA 2022 has 1776.86 +- 0.12 (-0.9 sigma). A measurement to +-0.02 MeV would test it six times more sharply. That can only come from outside.

### 3.3 The power of the replication tests [new; `power.py`]

Size a second source must have for 80% power at the first source's effect size, and at half of it, since first results overstate effects:

| test | effect in the first source | formulas needed | at half the effect |
|---|---|---|---|
| F007 exchange symmetry | 40.4% against 17.4% of eligible formulas | 33 | 103 |
| F007 scaling beyond units | 33.3% against 26.1% | 136 | 499 |
| F007 power law in some variable | 76.7% against 70.8% | 246 | 1,014 |
| F008 pi census | p = 0.0019 on 41 nodes | 93 (holding 38 pi nodes) | 373 |
| F006 limit links | 4 in 120 formulas, null 0 | 48 if the null maximum is 0; 128 if it is 2; 237 if it is 5 | |
| F005 shape-level transfer | 24 of 488 nodes against 1.8 | 10 (nodes treated as independent: optimistic) | 10 |

The Wikipedia run of iteration 91 (66 parsed equations) [new reading]:
- power-law share: the gate "above 53" had **power 0.20**; the count observed, 52, is above the 50.6 expected at the first source's rate;
- limit links: the gate "above the null maximum of 5" had **power 0.025**; 5 links with two true relations were observed where 2.2 were expected.

So the statement "external data did not confirm F006 or F007" (`summary.md`, item 22) is correct and incomplete: those tests could not have confirmed them. The acceptance rule of iterations 102 and 120 (50 equations) is adequate for two tests of six (exchange symmetry and shape-level transfer), and for limit links only if the source's null produces no link at all. This does not rescue the findings. It says the question is open in both directions, and it gives the size at which it closes.

### 3.4 Unification and the number of colours [new, derived; `structure.py`, part C]

Iteration 115 found that consistency allows every odd number of colours. Three independent counts ask whether one generation with N colours fits a single simple group in the way the observed one does:

| N colours | an antisymmetric pair of colours has N states (so the up-type antiquark fits) | SU(N+2): anomaly of the pattern | spinor of SO(2N+4) against the 4N + 4 fermions |
|---|---|---|---|
| 1 | no | -2 | 4 against 8 |
| 2 | no | -1 | 8 against 12 |
| **3** | **yes** | **0** | **16 against 16** |
| 4 | no | 1 | 32 against 20 |
| 5 | no | 2 | 64 against 24 |

All three hold at N = 3 and at no other value up to 9. So "three colours" moves from rung T4 to rung T2: forced, if the forces are one simple group. That hypothesis has this one success on the side of the representations and two failures elsewhere: the couplings miss a common point by 77 sigma without new particles [measured, it. 104], and the proton decay it implies has not been seen [memory]. The number of colours is in any case measured, not assumed, but not by every observable: with the charges that anomaly cancellation ties to N (Q_u = (N + 1)/(2N), Q_d = (1 - N)/(2N)) the neutral-pion decay amplitude, proportional to N (Q_u^2 - Q_d^2), equals 1 for every N and does not distinguish them (pointed out by an external review; Bär and Wiese); the rate of hadron production in electron-positron collisions, proportional to N (Q_u^2 + Q_d^2) = (N^2 + 1)/(2N) for the two light quarks, does (5/3 at N = 3, 13/5 at N = 5). The statement that N = 3 is singled out holds within the families of representations checked here and up to N = 9, not for every simple unifying group [corrected after review].

Scope: the statement concerns the observed pattern (all quarks in the basic colour representation), with one generation as an antifundamental plus an antisymmetric representation, or as one spinor. A product of groups that treats lepton number as one more colour works for any N [memory]. This is known physics; the tabulated check is ours.

### 3.5 Why twenty flavour numbers [new, derived; `structure.py`, part E]

For n generations each sector has n^2 + 1 physical numbers (2n masses, n(n-1)/2 angles, (n-1)(n-2)/2 phases), so the flavour inputs are 2(n^2 + 1):

| generations | flavour inputs | all inputs | CP-violating phases per sector |
|---|---|---|---|
| 1 | 4 | 17 | 0 |
| 2 | 10 | 23 | 0 |
| 3 | 20 | 33 | 1 |
| 4 | 34 | 47 | 3 |

The "20 of 28" that the synthesis called the largest hole is a count that follows from "three copies"; with one generation there would be four masses and nothing else. Three is the smallest number of generations with a CP-violating phase [derived], and the asymptotic freedom of the strong force allows at most eight [derived]. The number of light neutrinos is measured as three from the width of the Z [memory]. Nothing known forces three.

### 3.6 Where the scales sit [new; `structure.py`, part D]

One-loop crossings of the three couplings in the Standard Model: 1.0e13, 2.4e14 and 9.8e16 GeV. The scale at which the unique dimension-5 term gives a neutrino mass of 0.05 eV with a coupling of order one: 6.0e14 GeV. The Planck mass: 1.2e19 GeV. Between the weak scale and the Planck mass lie 16.9 decades, and these two unrelated estimates fall in the same four. With so few estimates, each defined with freedom, this is a remark and not a test [hypothesis]; it is listed because it is the only quantitative hint about where a missing node would sit.

## 4. What is certainly missing

The owner's question "maybe something is missing" has a definite answer if "missing" means that the present theory fails against data or against itself, as opposed to "unexplained". [memory throughout]

| missing | why it is certain | what is known about it | reachable here |
|---|---|---|---|
| the origin of neutrino mass | neutrinos change type, so they have mass; the theory with its 3 allowed terms gives none | the unique dimension-5 term; a new state below about 6e14 GeV | no |
| dark matter | rotation curves, lensing, the microwave background (5.36 times ordinary matter, it. 114) | no mass scale fixed; no short formula (it. 114); the axion would cost as many inputs as it removes (it. 116) | no |
| the excess of matter over antimatter | 6e-10 baryons per photon; the known CP violation is far too small | needs new CP violation; no scale fixed | no |
| quantum gravity | gravity fails as a quantum theory at the Planck scale | below 1.2e19 GeV | no |

By contrast these are **unexplained but not inconsistent**: the smallness of the cosmological term (123 decades) and of the Higgs mass term (34), theta_QCD (above 10), the pattern of masses, the number of generations. The first two are exactly the parameters of positive dimension (it. 118). The successful "stabilising variables" of the past (the charm quark, the third generation, the top mass, the Higgs boson) each came from a failure of the first kind, and for the last two the scale could be computed in advance. Today the theory is consistent with itself up to the Planck scale, which is why no new particle is forced at energies that can be reached.

## 5. Every direction, graded

Verdicts: **RUN** (do next), **HOLD** (worth doing after something else), **WATCH** (nothing to compute; measurements from outside decide), **STOP** (closed, with the reason), **OWNER** (needs a decision).

### A. Formulas (Q1)

| # | direction | state | ceiling | verdict | closes when |
|---|---|---|---|---|---|
| A1 | replicate F005 to F007 on the QUDT definitions | source feasible (it. 121): 371 equations, 215 in plain algebra, 99 to 144 fully dimensioned | the findings hold across sources, or are a property of one textbook | **RUN** | one registered run, gates sized by section 3.3 |
| A2 | Wolfram FormulaData as a further source | exists with a dimension per variable; size unknown | as A1, on laws and not on definitions | **OWNER** (account, licence) | |
| A3 | OpenStax key equations | exist; the publisher forbids ingestion into AI systems without permission | formula-level replication | **OWNER** (permission); not used | |
| A4 | derivation graph of the corpus (which laws are one law) | never built; 74 of 100 formulas survive the removal of duplicates (it. 49) | an honest effective sample size for every count | HOLD (after A1) | |
| A5 | equations of motion written by others (ODEBench 63, dysts 131 to 135) | exist; no instrument | bits explained by symmetry at the level where physics says structure lives | HOLD: needs a finder of symmetries of a vector field; model systems, not laws | |
| A6 | Lagrangians written by others for the Noether finder | none in readable form after five routes | | **STOP** searching; FeynRules model files need a different instrument | |
| A7 | a replication of the pi census (F008) | no source has enough pi (Wikipedia 1 node, QUDT 6 equations) | | HOLD: stays within one source, said so | a source with 38 pi nodes |
| A8 | cross-domain analogy of forms | negative with controls (F004) | | **STOP** | |
| A9 | more work on the project's own corpus | not independent by construction | | **STOP** | |

### B. Numbers (Q2)

| # | direction | state | ceiling | verdict | closes when |
|---|---|---|---|---|---|
| B1 | longer formulas, a larger GPU | 6 leaves done; a seventh needs 2.7e-12 | none | **STOP** (section 3.2) | |
| B2 | flavour numerology | 84 triples and 72 pairs done; 7 bits per quark number | none | **STOP** | |
| B3 | Koide for the leptons | 0.14% look-elsewhere; -0.9 sigma | a relation confirmed by a later measurement | **WATCH** | m_tau to +-0.02 MeV |
| B4 | scale sensitivity table (synthesis, candidate 5) | not done | the dependency graph with numbers on its arrows: which inputs the everyday world is sensitive to | **RUN** | one analytic iteration with a gate |
| B5 | meeting of the couplings | 77 sigma in the Standard Model | | **WATCH** | proton decay, new particles |
| B6 | the Higgs self-coupling near zero at the Planck scale | not examined here; a prediction of 126 GeV was published before the discovery [memory] | an economy of inputs that, as far as I recall, is not contradicted beyond about 3 sigma | HOLD: needs the published formulas read from the source, not from memory | |
| B7 | common cause (axion) | net 0 (it. 116) | | **WATCH** | axion searches |
| B8 | inputs as draws from a distribution | n = 9, indistinguishable (9%) | not testable | **STOP**; kept as the null | |
| B9 | co-variation of constants in time (direction D9 of the first plan) | never done | a table of published bounds; unification predicts fixed ratios of drifts | HOLD (literature only) | |
| B10 | cosmic coincidences | none beyond chance (it. 114) | | **STOP** | |

### C. Framework (Q3)

| # | direction | state | ceiling | verdict | closes when |
|---|---|---|---|---|---|
| C1 | how special is the content of the Standard Model | charges forced (it. 114); terms counted (3.1); colours under unification (3.4) | an exact statement: of all small anomaly-free chiral sets, how many have the observed properties | **RUN** | one exact enumeration with the question registered first |
| C2 | the number of generations | no constraint found; the minimum for CP violation is 3, the maximum 8 | none known | **STOP** unless a new condition is proposed | |
| C3 | the dimension of space | pi is three-dimensional (it. 105) | known arguments on stable orbits and atoms [memory] | **STOP** (literature) | |
| C4 | a catalogue of universe-independent numbers (critical exponents, loop coefficients) | partly in it. 113, 114 | a tidy list on rung T0 | HOLD, low value | |

### D. Method

| # | direction | verdict |
|---|---|---|
| D1 | a second analyst who sets gates blind (the open question of [`lessons.md`](lessons.md)) | **OWNER** |
| D2 | a single written report of the whole project | HOLD until A1, B4 and C1 are done |
| D3 | the name ATLAS and the visibility of the repository | **OWNER** (unchanged) |

## 6. The owner's intuitions, each with its outcome

| intuition | outcome |
|---|---|
| nature likes symmetry and ideal shapes | right, and it is rung T1: symmetry fixes which terms exist (3 of 45); spheres come from an extremum plus rotation (36 pi); conics from one sign |
| pi is the same in every universe | right, rung T0; its power measures dimension; in written laws it travels with h and epsilon (it. 113) |
| the laws are a dependency graph | yes; a direction exists only where information is lost; hubs are bookkeeping (it. 112); the arrows still lack numbers (B4) |
| influences cross scales rarely | right: only the two parameters of positive dimension are extreme (it. 118) |
| something is missing, a stabilising variable | four things are, by name (section 4); none at a reachable scale |
| maybe it is a distribution | cannot be tested with nine masses; kept as the null |
| a constant for the quasar transition | none (it. 112) |
| nuclei and atoms differ in other universes | yes: thresholds computed (it. 114) |
| dark matter | no formula; it costs inputs (it. 114, 116) |

## 7. The programme

```mermaid
graph TD
  S[state after 121] --> A1[122: replication of F005-F007 on QUDT, registered]
  S --> B4[123: scale sensitivity table]
  S --> C1[124: how special is the Standard Model content]
  A1 --> R[125: one report of the whole project]
  B4 --> R
  C1 --> R
  R --> W[watch list: predictions written now, decided by measurements]
  S -.-> O[owner: Wolfram licence, OpenStax permission, second analyst]
  O -.-> A1
```

1. **Iteration 122, replication on QUDT (A1).** The plan comes first and states the difference of population (definitions of quantities against the laws of a textbook); a parser check on planted equations; the constants vocabulary added to the symbol map; gates only for the tests the size is adequate for (exchange symmetry and shape-level transfer; limit links and the power-law share with their power stated; scaling beyond units only if the fully dimensioned set reaches 136; the pi census reported as untestable). One run. Either outcome is final for F005 to F007 as far as this repository can take them.
2. **Iteration 123, scale sensitivity (B4).** For about twenty observables from atoms to stars, the exponent with which each depends on each input; the gate written first (expected: at most eight inputs matter above an exponent of 0.1; if more do, the decoupling picture of iteration 118 is wrong).
3. **Iteration 124, the content of the Standard Model (C1).** Enumerate anomaly-free chiral sets of a few multiplets in small representations; register in advance which property is asked about (one doublet gives every mass; fits a simple group; baryon number comes out); report how many sets have it.
4. **Iteration 125, the report (D2).** One document: what was asked, the eight findings and their fate, the map of forced and free, the negatives, the watch list.

Stop rule: after step 4 no further numerical search on the inputs is opened unless a measurement on the watch list changes.

The same programme written out as a tree, with every leaf and every decision point: [`plan-tree.md`](plan-tree.md).

## 8. Watch list: statements written now, decided by others

| quantity | statement registered here | decided by |
|---|---|---|
| m_tau | 1776.9690 MeV if Koide's relation is exact (now -0.9 sigma at +-0.12) | a measurement to +-0.02 MeV |
| neutrinos | if their mass comes from the unique dimension-5 term, they are their own antiparticles | searches for neutrinoless double beta decay |
| proton | the four dimension-6 terms make it decay if their scale is near the crossing of the couplings (1e13 to 1e17 GeV) | proton-decay searches |
| axion | if one particle is to close both theta_QCD and dark matter, its decay constant is 3e11 to 9e11 GeV (it. 116; formula from memory) | axion haloscopes |
| cosmological term | a constant (the term of dimension 0); if it varies in time the count of inputs changes | galaxy surveys |
| alpha | recoil measurements with Rb and Cs disagree by 5.5 sigma (it. 103) | a third method |
| top pole mass | 170.8 GeV if lambda(M_Pl) = 0 exactly at the observed M_h and alpha_s (iteration 134; PDG average of hadron-collider measurements 172.57 +- 0.29 GeV, not a pole mass to better than about 0.5 GeV) | a threshold scan of top pairs at an electron-positron collider |

## 9. Limits

One analyst. Sections 3.1, 3.4 and 3.5 count field content, not independent operators, and leave out derivatives and field strengths. Section 3.2 uses one grammar (the integers 1 to 9, pi, e, five operations) and a chance model fitted to measured points and extrapolated beyond 6 leaves; the uncertainties of the mixing and neutrino numbers are from memory. Section 3.3 assumes binomial counts and the first source's effect sizes. Section 4 and the watch list are from memory. The grading of section 5 is a judgement; the reasons are given so that it can be disputed.
