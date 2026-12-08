# The README as of iteration 138

Kept whole, with its relative links moved one level down, when the README was rewritten after iteration 165 (records are not deleted). Where this page and the current README disagree, the current README and the records it cites are right: the figures here that give λ(M_Pl) = −0.0106 and a critical top pole mass of 170.8 GeV are the iteration-134 run, before the matching fits of iteration 146 (−0.0103 and 170.97 GeV; 171.15 GeV with four-loop QCD, iteration 164).

---

<p align="center"><img src="../../docs/figures/seed-function.svg" width="100%" alt="SEED as an inverse problem: is there one initialising parameter lambda behind the constants of physics? The question as equations O_k = F_k(lambda; K) and (lambda*, F*) = argmin [chi^2 + a C(F) + b R(F)]; the dimensionless outputs; what the repository has measured; the tree-level dependency graph; the mass hyperbola r_s/l_Pl = 2x, lambda_C/l_Pl = 1/x, alpha_G = x^2; running couplings; the Higgs quartic and its critical point; the one-loop criticality relation; ten families of seed functions; interactions as one kernel."></p>

# SEED: what physical formulas have in common, measured

**A computational research notebook. Evidence through iteration 138 (2026-12-07). Whole-project report: [docs/report.md](../../docs/report.md).**

> **The question.** Do the laws of physics share a hidden mathematical structure, something beyond what is already in textbooks?
>
> **The answer so far.** They share structure, and it can be measured, but every piece found so far is known physics: geometry, cycles, units, limits between theories, and a handful of reusable textbook fragments. Each was counted against random formulas built from the same ingredients. **No new law and no unexplained common generator were found.** The proposals that looked like more than that were tested and withdrawn, and the withdrawals stay on record.

**The figure above** sets out the seed question as an inverse problem: the measured constants are outputs, and the question is whether a short decoder F and one initialising parameter λ reproduce them, tested out of sample against random controls. Every curve in it is computed from the repository's data; the equations, the dependency graph and ten families of seed functions are explained in [docs/seed-function.md](../../docs/seed-function.md). It is a programme, not a result: no seed has passed such a test.

## Findings at a glance

| | Finding | Key number | Control | Standing |
|---|---|---|---|---|
| **F005** | Laws are built from shared pieces | 11 pieces save **9.3%** (826 bits) | relabelled corpora: 4 bits | holds in two sources; the transfer is mostly one ratio shape |
| **F008** | π in a formula is a sphere, a cycle or a Gaussian | **56%** of π nodes explained by rules written first | permutation p = 0.0019 (iteration 130, 100,000 permutations: 0.0012) | holds with the authors' units |
| **F007** | Formulas have simple symmetries | exchange symmetry **23 / 57** | shuffled formulas: 9.9 | holds with the authors' units; weak; undecided on QUDT |
| **F006** | Theories are linked by exact limits | 4 links, 3 relations; finder recall **20 / 21** | relabelled copies: 0 | **not reproduced** on QUDT (0 links, 5.1 expected); reproduced weakly on the Wikipedia list of Constantin et al. (2 links, both a law and its generalisation) |
| **F003** | No short numerical formula for mass ratios | 0 matches within 3σ | planted recall 95% | negative, with measured power |
| **F004** | Shared forms are domain-specific | 25 cross-domain classes | label shuffle: same count | negative |
| **F001** | ~~Units fix most laws~~ | Feynman **26%** unit-fixed | random sets of quantities: 47.6% | **withdrawn** |

Full statements, caveats and withdrawal reasons: [findings/](../../findings/README.md).

## A picture of the result

```mermaid
flowchart TD
    L[A law of physics] --> U[Units<br/>fix less than chance: F001 withdrawn]
    L --> P[Shared pieces<br/>Lorentz, Planck, Doppler factors: F005]
    L --> N[The leftover number<br/>π from sphere, cycle or Gaussian: F008]
    L --> S[Simple symmetries<br/>exchange and scaling: F007]
    L --> X[Exact limits to other laws<br/>relativity to Newton: F006]
    P --> K[All known physics]
    N --> K
    S --> K
    X --> K
    K --> R[No unexplained common generator found]
```

*Figure 1. Each arrow is a measured claim with a control. All of them point to known principles.*

## The findings in plain words

### F005. Laws are made of reusable pieces
Written as expression trees, the 100 formulas of the Feynman benchmark repeat the same sub-expressions much more often than random formulas with the same shapes and the same quantities do. A dictionary of 11 pieces, among them the Lorentz factor `1/sqrt(1 - v²/c²)`, the Planck occupation factor `1/(e^x - 1)` and the Doppler factor, shortens the whole set by 9.3%. Relabelled copies of the corpus compress by almost nothing. With duplicate templates removed, 355 bits are still saved on 74 formulas.
*Limit:* the dictionary does not carry over by name to formulas from other books; on a second source (QUDT definitions of quantities) what transfers is mostly one idiom, the ratio of two quantities ([iteration 122](../../docs/iterations/iter-122-report.md)). [F005](../../findings/F005-laws-are-compressible-by-shared-pieces.md)

### F008. Where π comes from
Every π in the formulas was classified by rules written before the count. Most come from one of three places: the surface or volume of a sphere or circle (`4πr²`, `2πr`), a full cycle (`2π` that disappears when `h` is replaced by `ħ = h/2π`), or the normalisation of a Gaussian (`√π`). The number in front of π is tied to the quantity next to it (a `4` goes with `r²`, a `2` with a single length or with a time), far beyond chance. In 11 of 14 formulas that contain π and Planck's constant, writing `h = 2πħ` removes every π.
*Limit:* still untested on a second equation set. [F008](../../findings/F008-pi-is-geometry-cycle-or-normalisation.md)

### F007. Formulas have simple symmetries
Many formulas stay the same when two quantities of the same kind are swapped (two masses, two charges), and many allow a scaling that units alone do not explain. Both happen more often than in shuffled formulas, and both results hold when the dimensions come from the dataset's authors instead of this project.
*Limit:* weak effects, one family of textbook formulas; the QUDT replication could not decide it (three tests under their power threshold). [F007](../../findings/F007-simple-structural-symmetries.md)

### F006. Theories are connected by exact limits
Taking a quantity to zero or infinity in one formula reproduces another formula exactly, as when relativistic energy at small speed becomes Newtonian kinetic energy. The finder recovers 20 of 21 planted pairs, and the links are sparse. A map of these limits between theories is in [docs/limit-tree.md](../../docs/limit-tree.md).
*Limit:* not confirmed on 66 equations parsed from Wikipedia, and **not reproduced** on 153 QUDT definitions (0 links where 5 were expected): it describes one corpus of laws. [F006](../../findings/F006-limit-relations-between-laws.md)

### The negatives
- **F001, withdrawn.** On the project's own curated corpus, 61% of laws looked fixed by their units up to one number. On an independent corpus the share is 26%, *below* random sets of the same quantities (47.6% with the authors' units). The 61% was a property of short curated laws, not of physics.
- **F003.** No formula of up to five symbols over `1…9, π, e` matches any of the 22 CODATA ratios known to 10⁻⁹ or better, and none of up to six matches the six known to 1.5·10⁻¹⁰ or better (a CUDA enumeration of 25 million level-five values, equal to the CPU version at four symbols). Each extra symbol costs about two orders of magnitude of usable precision, so for less precise constants the statement is “could not have been found”.
- **F004.** Identical forms across domains occur no more often than chance predicts once labels are shuffled.

## Constants: what follows from what

<p align="center"><img src="../../docs/figures/header.svg" width="100%" alt="SEED header: the Standard Model Lagrangian; the seed as the set S of 28 inputs, with observables O_k = F_k(S); the Higgs quartic lambda with V(H) = -mu^2|H|^2 + lambda|H|^4 and the criticality condition lambda = beta_lambda = 0 at the Planck scale, which would remove one input; measured lambda(M_Pl) = -0.0106, needing a top pole mass of 170.8 GeV; p = 0.0012."></p>

A second line of work asks whether the constants themselves follow from one another ([map](../../docs/constants-map.md), iterations 103-106), and then what the structure of the free numbers looks like (iterations 112-120; the analytic map with every statement tagged measured, derived, memory or hypothesis is [docs/synthesis.md](../../docs/synthesis.md)).

- **Many do.** Eight atomic constants (Rydberg, Bohr radius, Hartree energy and others) are the fine-structure constant, the electron mass and SI conventions rewritten. The fine-structure constant at 91 GeV, 1/127.93, follows from its value at rest, 1/137.036, and the masses of the charged particles (computed 127.931 against 127.930 ± 0.008).
- **The forces do not meet.** Run up in energy, the electromagnetic, weak and strong couplings of the Standard Model miss a common point by 77 standard deviations. They would meet if supersymmetric partners existed at 1-3 TeV, which have not been found.
- **28 inputs remain** in the particle-physics and gravity catalogue (27 pure numbers once one mass is the unit; 33 with the cosmological inputs, see below). Where relations between measurements fail to close, the cause is so far on the measurement side: alpha from rubidium against caesium (5.5σ), the CDF W mass (4.5σ). One relation, Koide's for the lepton masses, closes to 0.9σ with no theory behind it.
- **Some numbers are forced, others are not.** Anomaly cancellation together with the Higgs couplings that give the fermions mass fixes the charges 2/3, -1/3, -1 for one generation and makes a proton-plus-electron system neutral, but it does not fix the neutron's charge once a right-handed neutrino is allowed (a free B - L direction), it leaves every odd number of colours for one generation, and it says nothing about the number of generations ([iteration 115 and its erratum](../../docs/iterations/iter-115-report.md)). The free-input count is 33 once the cosmological numbers are included, and a candidate that explains two of them (the axion) adds two others ([iteration 116](../../docs/iterations/iter-116-report.md)). In the textbook formulas π is nearly absent from boost-type laws, with one exception that takes it from a sphere ([iteration 117](../../docs/iterations/iter-117-report.md)).
- **The most extreme numbers are the ones sensitive to every scale.** Of 33 free numbers, the two with positive mass dimension (the cosmological term, 123 decades from its natural size, and the Higgs mass term, 34) are the smallest, and the third, the weakness of gravity, comes out of a strong coupling of about 1/50 at the Planck scale through an exponential ([iteration 118](../../docs/iterations/iter-118-report.md)). Among the flavour numbers only the lepton Koide relation survives a look-elsewhere over all nine masses ([iteration 119](../../docs/iterations/iter-119-report.md)). A second independent source of formulas with units has now been searched through four routes without result ([iteration 120](../../docs/iterations/iter-120-report.md)).
- **Symmetry fixes which terms exist, and none of their sizes.** Of 45 ways two fermions could form a mass term, the gauge symmetry allows 3, and those three exist; baryon and lepton number come out conserved without being assumed. The 20 numbers multiplying those terms are not constrained by anything known, and the data hold too few bits (263 in all) to confirm a formula for them: 24 of 30 measured inputs could confirm at most a one-symbol formula ([analysis](../../docs/analysis-120.md), sections 3.1 and 3.2).
- **The π factors in these laws are set by three-dimensional geometry** (the number π itself does not depend on the dimension; the coefficients do). The 4π of Coulomb's law, the √π of the Maxwell distribution and the π²/15 of black-body radiation are what three dimensions give; in other dimensions all three change ([iteration 105](../../docs/iterations/iter-105-report.md)).
- **The dependencies form a graph, and its direction is not given.** There are about 10^139 possible dependency graphs on 28 inputs; which numbers count as the "seed" is a convention for invertible relations (45 of 55 pairs of atomic constants work), and the apparent hubs vanish once definitions are removed ([iteration 112](../../docs/iterations/iter-112-report.md)). The analytic map of what is measured, derived and open is [docs/synthesis.md](../../docs/synthesis.md).

### The ladder of necessity

![The ladder of necessity: five rungs from mathematics (pi, zeta values) through symmetry and consistency (forced charges, 3 of 45 mass terms), extremal principles, scales set by couplings, to the 28 free inputs; arrows show the charges moved from free to forced and lambda criticality as a candidate relation](../../docs/figures/seed-ladder.svg)

*Figure 2. What is fixed by what. Each rung names the records that put an item there; the figure is drawn by `scripts/make_figures.py`, which also draws the header, from numbers copied from those records.*

### The one relation between two inputs with a mechanism: Higgs near-criticality

![Infographic: the Higgs self-coupling lambda, its origin, the condition lambda = beta = 0 at the Planck scale, and how far the measured values are from it](../../docs/figures/lambda-criticality.png)

*Figure 3. The Higgs self-coupling λ sets the shape of the vacuum (m_H² = 2λv², λ ≈ 0.13). Run up in energy with three-loop equations it crosses zero near 4·10¹⁰ GeV and ends at λ(M_Pl) = −0.0106 with almost no slope. The condition "λ and its beta function vanish at the Planck scale" (Froggatt and Nielsen 1995) would make the Higgs mass follow from the top mass; it needs a top pole mass of 170.8 GeV against the measured 172.57 ± 0.29. Of 20,000 random (M_t, M_h) only 23 (uniform prior) and 4 (log-uniform prior) are as close, p = 0.0012 and 0.00025: a lead worth about 10 to 12 bits, not a finding, and not a blind test ([iteration 134](../../docs/iterations/iter-134-report.md); figure: `experiments/2026-12-07-iter134/figdata134.py` and `figure134.py`).*

**Results of iterations 112 to 121.** None of these is a finding in the sense of `findings/` (they are counts, analytic bookkeeping or tests on one source); each has a gate or a null written before the run.

| Iteration | Question | Result | Standing |
|---|---|---|---|
| [112](../../docs/iterations/iter-112-report.md) | How many dependency graphs are possible? Is a hub real? | about 10^139 graphs on 28 nodes; 45 of 55 atomic seed pairs valid; hubs vanish without definitions | descriptive |
| [113](../../docs/iterations/iter-113-report.md) | Is π a universe-independent starting point? | 43% of 120 formulas name no constant; π travels with h (94%) and ε (68%); expectation of ≥50% constant-free π **not met** (15%) | lead not supported as registered |
| [114](../../docs/iterations/iter-114-report.md) | What is forced? What do constants set? Dark matter? | charges 2/3, −1/3, −1 and neutral atoms forced; Z < 1/α = 137; hydrogen lost at α × 2.01 (proton mass fixed) or × 1.65 (proton mass following M_Z), from a model that overstates the margin by 29% ([iteration 123](../../docs/iterations/iter-123-report.md)); no cosmic coincidence beyond chance | forced numbers computed; coincidences negative |
| [115](../../docs/iterations/iter-115-report.md) | Is the number of colours forced? | every odd N_c passes anomaly cancellation with Witten's condition; generations not fixed | not forced |
| [116](../../docs/iterations/iter-116-report.md) | Can one node close two holes (axion)? | free inputs are **33**, not 28; axion net 0; the one on-paper economy (SU(5)-type) is contradicted by iteration 104 | explanation costs inputs |
| [117](../../docs/iterations/iter-117-report.md) | Does π avoid boost-type formulas? | 1 of 13 against 36% (p = 0.036); domain-matched control p = 0.15 | marginal, confounded |
| [118](../../docs/iterations/iter-118-report.md) | Are the mysterious numbers the relevant ones? | cosmological term (123 decades) and Higgs μ² (34) are ranks 1–2 (p = 0.002); gravity's weakness follows from α_s⁻¹ ≈ 52 | supported as bookkeeping |
| [119](../../docs/iterations/iter-119-report.md) | Any flavour pattern beyond Koide? | registered gates not met; post hoc, only the lepton triple survives a look-elsewhere (0.14%) | one relation, no mechanism |
| [120](../../docs/iterations/iter-120-report.md) | A second independent source (Wikidata, web)? | none meets the rule | negative; decision open |
| [121](../../docs/iterations/iter-121-report.md) | Is there a second source outside the dataset indexes? | QUDT units vocabulary: 371 definitions holding an equation, 144 fully dimensioned; adequate for two tests, borderline for two, useless for the pi census | feasible; replication not yet run |
| [122](../../docs/iterations/iter-122-report.md) | Do F005 to F007 hold on the QUDT definitions? | F005 transfers (322 of 803 nodes, 292 of them the ratio shape); **F006 fails** (0 links, 5.1 expected, power 0.96); F007 undecided (three tests under 0.80 power) | mixed; F006 narrowed to one corpus |
| [123](../../docs/iterations/iter-123-report.md) | Which of the 32 numbers do atoms, nuclei and stars depend on? | 22 observables: atoms on alpha, y_e, v/M_Pl; proton mass on alpha_s (exponent 5.44 after the erratum in the report; first 5.9), quark masses at most 0.07; 14 inputs silent, rank 14; both gates not met; hydrogen thresholds alpha x 2.01 or x 1.65 depending on what is held fixed; revised after an external review (proton-mass scaling, neutron phase space) | bookkeeping; decoupling holds in part |
| [124](../../docs/iterations/iter-124-report.md) | How special is the content of the Standard Model? | recomputation of known work: with 5 multiplets the observed generation is the only set (up to 3 <-> 3bar) where one Higgs doublet gives every fermion a mass; 151 sets at 6 share this; neutral hydrogen follows from anomalies, a neutral neutron does not | minimal, not selected; exact counting |
| [125](../../docs/iterations/iter-125-report.md) | For which parameters do hydrogen and deuterium exist? | hydrogen lost at alpha x 2.0 (range 1.6 to 2.5) or quark-mass difference x 0.6; deuteron bound below about 2.5 times the real light-quark mass (one lattice spacing); charges per theory (hydrogen 0 always, deuterium 0 only in the standard assignment); conditions combined only by assuming independence | bookkeeping of published results |
| [127](../../docs/iterations/iter-127-report.md) | Is the seed one number? | along the Higgs-vev line hydrogen is stable and the deuteron bound for a vev x 0.5 to 2.4 (2.7); the observed value is in the middle; direction is a choice and the seed as a whole is not one number; no test of primes, factorials or Fibonacci numbers is possible on integers 1 to 8 | bookkeeping of published results |
| [128](../../docs/review-128.md) | What did the project overlook, and where to look? | prior art for the Higgs-vev window (published 0.39 to 1.64 against our 0.50 to 2.4, different criteria); no project-wide statistics; lead 33 and the count of inputs narrowed; post hoc: the Z6 quotient leaves only the observed skeleton among the sets of iteration 124 | review |
| [129](../../docs/iterations/iter-129-report.md) | Do the published Higgs-vev windows agree with iteration 127? | lower edge: yes, one input differs (0.39 against 0.50 to 0.53); upper edge: no, a stable deuteron is lost at 1.3 to 1.9 times the vev (a condition iteration 127 did not ask), and published edges disagree by a factor of two | post hoc; iteration 127 corrected |
| [130](../../docs/iterations/iter-130-report.md) | Do the null-based results survive nulls large enough to resolve them, and a correction for the number of probes? | F006, F007, F008: yes, p = 0.001 to 0.002 with 1,000 to 100,000 draws; in a table of 21 tests 4 pass a correction over all 169 probes; F005 rows are limited by 100-draw nulls and need a rerun | confirm, post hoc table |
| [132](../../docs/iterations/iter-132-report.md) | How many operators does symmetry allow, exactly? | published counts reproduced (2, 84, 30, 993; 12, 3,045); renormalisable level: 13 operators for one generation, 61 for three, of which the theta term of QCD is one and is absent | count |
| [133](../../docs/iterations/iter-133-report.md) | Do F005 and F006 hold on corpora that other people assembled? | F006: 2 exact limit links against a null maximum of 1 (gate met), both a law beside its generalisation; F005: not gated for power, transfer is the ratio shape again | replicate |
| [134](../../docs/iterations/iter-134-report.md) | Is the Higgs unusually close to criticality at the Planck scale? | yes under both registered priors: p = 0.0012 and 0.00025 (about 10 to 12 bits); lambda(M_Pl) = 0 would need a top pole mass of 170.8 GeV | test, not blind |
| [135](../../docs/iterations/iter-135-report.md) | Which equations of motion does space-time symmetry allow? | for a real scalar to order 2: Lorentz boosts leave Klein-Gordon (one free ratio, the mass); Galilean boosts leave no time derivative; with the phase rule of mass m they leave exactly the Schrodinger operator i d_t + Lap/(2m) | recomputation of known physics; review-128 item 7 |
| [136](../../docs/iterations/iter-136-report.md) | Does the Z6 quotient of the gauge group select the observed fermion content? | without SU(2) triplets and up to 6 multiplets, yes (charges up to 18/6); with a seventh multiplet, 2 other contents; with triplets, one already at size 5 that also gives every fermion a Higgs mass, with exotic charges | registered gate not met; lead 40 narrowed |
| [138](../../docs/iterations/iter-138-report.md) | Are textbook dynamical systems (ODEBench) more symmetric than random systems of the same shape? | no: scalings 3, translations 1, sign flips 15, time reversal 6 of 36 systems, all within a null of 1,000 random placements of their variables (upper p >= 0.18); the reversible ones are the frictionless ones, but the operators already give that | no evidence (explore) |

## What was already known

Most of these results have a long history. What this repository adds is measurement: specific counts on specific corpora, each against a stated random baseline.

| Result here | Earlier work |
|---|---|
| units constrain the form of laws | Buckingham (1914), Bridgman (1922): dimensional analysis |
| formulas have symmetries, separability and compositional structure | Udrescu and Tegmark, *AI Feynman* ([arXiv 1905.11481](https://arxiv.org/abs/1905.11481)), whose benchmark is used here |
| statistics of what formulas are made of | Guimerà et al. (2020), the "Bayesian machine scientist", priors learned from Wikipedia formulas |
| exact limits between theories | Bohr's correspondence principle; the "cube of theories" over c, ħ and G (Bronstein, Okun) |
| symmetries and conservation laws | Noether (1918) |
| 2π as the natural constant of cycles | Palais, "π is wrong!" (2001), and the τ debate |
| how many units are fundamental | Duff, Okun and Veneziano, *Trialogue on the number of fundamental constants* ([arXiv physics/0110060](https://arxiv.org/abs/physics/0110060)) |
| chance in numerical coincidences | Eddington and Dirac's numerology; Amir, Lemeshko and Tokieda ([arXiv 1603.00299](https://arxiv.org/abs/1603.00299)) |

References without a link are cited from general knowledge and were not rechecked for this page. The searched notes are in [docs/prior-art.md](../../docs/prior-art.md), a first pass and not a systematic review.

## How the work is done

```mermaid
flowchart LR
    A[Formula corpora and constants] --> B[Dimensions, canonical forms]
    B --> C[Pieces, limits, symmetries]
    C --> D[Random baselines, planted examples, held-out sets]
    D --> E[Findings with scope, or withdrawals]
    E --> F[Test on a second source]
```

- **Plan first.** Every test has its gate and its random baseline written down before it is run ([docs/iterations/](../../docs/iterations/)).
- **Every search is logged**, including failures, in the [probe log](../../experiments/probes.md) and the [negative-results ledger](../../docs/negatives.md).
- **A finding needs scope, a survived control and its caveats.** Otherwise it stays in the iteration reports.
- **Outside information ends slow errors.** In the project's own ledger of 108 iterations, errors that lived more than five iterations were all ended by a null, a corpus the project did not write, or a held-out source ([lessons](../../docs/lessons.md)).
- **Structure means description length saved against a stated control.** Exact dimension vectors and Buckingham–Pi groups show what units already fix. Pieces, limits and symmetries are measured on top of that. Definitions are in [docs/definitions.md](../../docs/definitions.md) and [docs/methodology.md](../../docs/methodology.md).

## Data

| Material | Role and limits |
|---|---|
| Own corpus: 166 equations, 12 domains | Written by the project; used for development and a frozen held-out split, not as independent evidence |
| AI Feynman: 100 + 20 formulas | Assembled by others; the main test set. Dimensions come from the authors' unit table, a third-party copy, which agrees with the project's own assignments in 96% of entries |
| Wikipedia: 66 parsed equations | Second source; no usable units; limit and scaling tests did not meet their gates there |
| CODATA 2022 | Numerical searches |
| PDG 2024 values; Planck 2018 and SPARC values | Running couplings, unification, dark-matter and cosmic ratios (`data/pdg-2024/`, `data/cosmology/`); read from reviews and search summaries, section numbers recorded |
| Wikidata (probe) | 13 per-symbol-annotated formula statements and 126 physical-quantity formulas; not usable as a source ([iteration 120](../../docs/iterations/iter-120-report.md)) |
| QUDT quantity kinds (`data/qudt/`, CC BY 4.0) | 1,242 quantity kinds with dimension vectors, 371 defined by an equation; the second source of [iteration 122](../../docs/iterations/iter-122-report.md): 153 equations parsed, 83 dimensioned and homogeneous; definitions of quantities, a different population from textbook laws |

The gap was a **second independent set of formulas with units**. Four routes through dataset indexes found none ([iteration 102](../../docs/iterations/iter-102-report.md), [120](../../docs/iterations/iter-120-report.md)); a units ontology, QUDT, turned out to hold one ([iteration 121](../../docs/iterations/iter-121-report.md)), and the replication of F005 to F007 on it ([iteration 122](../../docs/iterations/iter-122-report.md)) transferred the shared pieces (mostly one ratio shape), did not reproduce the limit links and left the symmetry tests under their power threshold. The earlier replication on Wikipedia had power 0.20 and 0.025, so its failure decided nothing ([analysis](../../docs/analysis-120.md), section 3.3). Still missing: a machine-readable list of Lagrangians written by others, and any source with enough pi to replicate F008.

## Limitations

The corpora are finite and textbook-oriented, and several formulas may encode one principle. Results depend on grammar, tokenisation and the choice of random baseline. P-values are local to each reported test, not a significance level for the whole programme. Negative search results are bounded by measured recall and precision. Earlier documents keep their historical interpretations next to later corrections; see the [critical review](../../docs/critical-review.md).

## Reproduce

Python 3.11+, SymPy and NumPy; pytest for checks. From the repository root, in PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -e '.[dev,latex]'
.venv\Scripts\python.exe -m seed.cli validate
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe scripts/audit_docs.py
```

Current state: 117 tests pass (two of them need the GPU engine and skip without it); validation loads 155 symbols and 166 dimensionally consistent equations. These checks verify the code, not the hypotheses.

```powershell
.venv\Scripts\python.exe -m seed.cli pi G M r c
.venv\Scripts\python.exe -m seed.cli determinacy --list
.venv\Scripts\python.exe -m seed.cli analogy --members --shuffle 100
.venv\Scripts\python.exe -m seed.cli meter
.venv\Scripts\python.exe -m seed.cli ledger --nodes
.venv\Scripts\python.exe -m seed.cli atlas
```

Each claim links to an iteration report, which points to its dated script and saved output in `experiments/`. To rerun a recent result, for example iteration 118: `.venv\Scripts\python.exe experiments/2026-12-07-iter118/operators118.py` (the CUDA meter of iteration 107 needs `experiments/2026-12-07-iter107/build.bat`, an NVIDIA GPU and MSVC). For many runs of the Standard Model couplings at once, build the GPU engine with `src\seed\rgegpu\build.bat`; without it the same calls run on the CPU ([docs/compute.md](../../docs/compute.md)).

## Repository map

| Location | Purpose |
|---|---|
| [findings/](../../findings/README.md) | Results with scope, controls, caveats and withdrawals |
| [docs/summary.md](../../docs/summary.md) | Numbered summary of everything established |
| [docs/synthesis.md](../../docs/synthesis.md) | Analytic map: what is measured, derived, from memory or hypothesis; hypotheses and candidate tests |
| [handoff.md](../../handoff.md) | Where the work stopped: the state in five lines, next steps, what waits for the owner, how to work on this machine |
| [docs/framework-core.md](../../docs/framework-core.md) | How the work runs: layers of frameworks, one step of work, weight of results, who decides, canonical and history pages |
| [docs/plan-graph.md](../../docs/plan-graph.md) / [docs/plan-tree-full.md](../../docs/plan-tree-full.md) | The only live plan (a tree graph with node cards) and the whole plan as one generated tree; [docs/plan-tree.md](../../docs/plan-tree.md) is the history |
| [docs/analysis-120.md](../../docs/analysis-120.md) | Every direction graded (run, hold, watch, stop), what is forced and what is free, the programme and the watch list |
| [docs/lessons.md](../../docs/lessons.md) / [docs/history/](../../docs/history/README.md) | The ledger of 108 iterations and the two rules drawn from it |
| [docs/constants-map.md](../../docs/constants-map.md) | Dependencies among constants, with closure and non-closure |
| [docs/leads.md](../../docs/leads.md) / [docs/owner-checkpoint.md](../../docs/owner-checkpoint.md) | Leads with failure criteria; decisions waiting for the owner |
| [docs/iterations/](../../docs/iterations/) | Plans and reports, one pair per iteration |
| [experiments/probes.md](../../experiments/probes.md) | Every search, including failures |
| [docs/negatives.md](../../docs/negatives.md) / [docs/critical-review.md](../../docs/critical-review.md) | Negative results and methodological reassessment |
| [docs/limit-tree.md](../../docs/limit-tree.md) | Limits connecting theories |
| [docs/prior-art.md](../../docs/prior-art.md) | Literature notes |
| `src/seed/` | Python package: dimensions, canonical forms, Buckingham–Pi, mining, meter, ATLAS |
| `src/seed/rgegpu/`, [docs/compute.md](../../docs/compute.md) | The GPU engine for the three-loop Standard Model running (kernel generated from `rge134.py`), with the machine, the checks, the speed and the rule for reduced precision; checks in [experiments/2026-12-07-compute/](../../experiments/2026-12-07-compute/README.md) |
| `data/` | Source snapshots with provenance ([data/README.md](../../data/README.md)) |
| [research/electron-proton-seed/](../../research/electron-proton-seed/README.md) | The owner's independent notes (translated): m_e/m_p as a seed coordinate, c, a varying Hubble rate, and A4 / U(2)^3 texture microtests against masses and CKM; scripts re-run, not registered iterations |
| `docs/figures/`, `scripts/make_figures.py`, `scripts/make_seed_function_figure.py` | README figures: the seed-function figure at the top (SVG, matplotlib, computed from the iteration-134 profile and CODATA/PDG masses), header and ladder (SVG, drawn by the script without dependencies) and the iteration-134 infographic (PNG, from `experiments/2026-12-07-iter134/figure134.py`) |
| [docs/seed-function.md](../../docs/seed-function.md) | The seed as an inverse problem: equations, what is already derived, the mass hyperbola, reduction of couplings, Higgs criticality as a template, ten families of seed functions, what would count |
| [docs/classification.md](../../docs/classification.md) / [docs/review-packet-139.md](../../docs/review-packet-139.md) | Classification of inputs and symbols; what to give an outside reader |
