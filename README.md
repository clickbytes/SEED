<p align="center"><img src="docs/figures/header.svg" width="100%" alt="SEED and FOUNDATION: the Standard Model Lagrangian; the seed as the set S of 28 inputs, with observables O_k = F_k(S); the Higgs quartic lambda and the FOUNDATION, the condition lambda = beta_lambda = 0 at the Planck scale, which would remove one input; measured lambda(M_Pl) = -0.0103, critical top pole mass 170.97 GeV (171.15 with four-loop QCD), m_t(m_t) = 161.44 GeV."></p>

# SEED

> **Programme update (2026-12-14):** SEED now investigates minimal generative structures for laws, parameters and admissible histories. The original numerical inverse problem remains SEED-I. FOUNDATION is optional, not a universal premise. See [universal scope and priorities](docs/universal-research.md) and [UV session handoff (pending reproduction)](docs/uv-session-handoff.md).


**Status: a computational research notebook, not a theory.** Evidence through iteration 165 (2026-12-07). Unpublished and not peer reviewed. Nothing new has been found in the structure of known laws. One candidate relation, the FOUNDATION, carries sealed numerical predictions that no measurement has yet decided. This repository says of every statement whether it was measured, computed, imported or is open.

**Where things stand:** [handoff.md](handoff.md) (the state in five lines, what waits for the owner) · [docs/predictions.md](docs/predictions.md) (the sealed envelope) · [docs/plan-graph.md](docs/plan-graph.md) (the only live plan). Whole-project report through iteration 138: [docs/report.md](docs/report.md).

Author: Paweł Potępa (clickbytes).

[Exploratory control](docs/dispersion-control.md) asks which assumptions recover relativistic dispersion from a speed limit.

## The idea

> Behind the measured constants of physics there may be a short list of inputs, **the SEED**. Below it there may be one condition on the Higgs field at the Planck scale, **the FOUNDATION**, which removes one input and ties the Higgs mass to the top mass. This repository measures what can be measured about both, against random controls, and writes its predictions down before they are tested.

$$O_k = F_k(\lambda;\,K)\qquad\text{the SEED: the outputs from one decoder and one parameter}$$

$$\lambda_H(M_{\rm Pl}) = 0,\qquad \beta_{\lambda_H}(M_{\rm Pl}) = 0\qquad\text{the FOUNDATION: conditions F1 and F2}$$

| | SEED | FOUNDATION |
|---|---|---|
| What it is | the question whether the measured constants follow from a short list of inputs (28; 33 with the cosmological ones) | the condition λ_H = β_λ = 0 at M_Pl (λ_H is the Higgs quartic; the seed parameter λ of the first equation is a different object) |
| Standing | a programme; no seed has passed an out-of-sample test against random controls | a postulate (Froggatt and Nielsen 1995; Shaposhnikov and Wetterich 2009); the only relation between two inputs here with a mechanism |
| Measured or computed | structure in formulas is known physics (F001 to F008); the forces do not meet (77σ); the dependency graph has no preferred direction | λ_H(M_Pl) = −0.0103 at M_t 172.57; critical top pole mass 170.97 ± 0.48 GeV at three loops (E1), 171.15 with four-loop QCD; m_t(m_t) = 161.44 ± 0.29 GeV (E14); the measured Monte Carlo mass sits above it (T = 2.12, row E1) |
| What would decide it | a prediction that no search could have tuned | a threshold scan of top pairs (0.1 GeV), α_s to ± 0.0001, and an empty desert (below) |
| Where | [findings/](findings/README.md), [docs/seed-function.md](docs/seed-function.md) | [docs/foundation.md](docs/foundation.md), [docs/predictions.md](docs/predictions.md), [DESSERT](https://github.com/clickbytes/dessert) |

![SEED as an inverse problem: the question as equations, the dimensionless outputs, what the repository has measured, the tree-level dependency graph, the mass hyperbola, running couplings, the Higgs quartic and its critical point, the one-loop criticality relation, ten families of seed functions, interactions as one kernel.](docs/figures/seed-function.svg)

*Figure 1. The seed question as an inverse problem; every curve is computed from the repository's data ([docs/seed-function.md](docs/seed-function.md)). The running of the Higgs quartic in it is the profile of iteration 134, before the matching fits of iteration 146: it reads λ_H(M_Pl) = −0.0106 where the later value is −0.0103. A programme, not a result.*

## From SEED to FOUNDATION

How the second follows from the first. Each step names the record that carries it.

| # | Step | Standing | Record |
|:-:|---|---|---|
| 1 | Formulas share structure: reusable pieces, exact limits, simple symmetries, π from geometry. All of it is known physics | ✅ measured against controls | F005 to F008, [findings/](findings/README.md) |
| 2 | No short formula fits the mass ratios; units fix less than chance | ✅ negative, with measured power | F003, F001 (withdrawn) |
| 3 | The inputs stay: 28 (33 with cosmology). Symmetry fixes which terms exist, not their sizes; the forces miss a common point by 77σ | ✅ counted | iterations 112 to 124, [docs/synthesis.md](docs/synthesis.md) |
| 4 | One relation between two inputs has a mechanism: the Higgs quartic runs to nearly zero at the Planck scale | ✅ computed; a lead, not a blind test (p = 0.0012, 0.00025) | iteration 134 |
| 5 | Written as two conditions it is the FOUNDATION. With the Standard Model alone F1 fixes the top mass, and the short-distance mass m_t(m_t) = 161.44 ± 0.29 GeV | ✅ sealed before any scan | E1, E14, iteration 164 |
| 6 | F2 is then not met: β_λ = +1.3·10⁻⁴ at 170.97 GeV (the Standard Model alone). With a resident that meets F1 at the measured top mass β_λ is +7.0·10⁻⁵ at every mass of the resident, seven standard errors above zero. F2 adds no condition on the resident, so F1 and F2 predict no mass for one resident | 📥 D3 and D4 in [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY); ✅ computed in [DESSERT](https://github.com/clickbytes/dessert) (P9, P10) | imported and recomputed there, not here |
| 7 | Every number of step 5 assumes that nothing lives between the top quark and M_Pl, the **desert**. That assumption is written as one budget, B = 0.0019 in λ_H, with the top mass as its meter. The meter reads a positive transfer of about +0.010 (five budgets). Bosons can supply it, fermions cannot; the simplest dark-matter filler is excluded, a singlet with a vacuum value and the SMASH field both fit, and the data do not choose between them (the axion included) | ⚖ open: [DESSERT](https://github.com/clickbytes/dessert), studies P3 to P10 | [docs/foundation.md](docs/foundation.md) |

## What is measured

| | Finding | Key number | Control | Standing |
|---|---|---|---|---|
| **F005** | Laws are built from shared pieces | 11 pieces save **9.3%** (826 bits) | relabelled corpora: 4 bits | holds in two sources; the transfer is mostly one ratio shape |
| **F008** | π in a formula is a sphere, a cycle or a Gaussian | **56%** of π nodes explained by rules written first | permutation p = 0.0019 (100,000 permutations: 0.0012) | holds with the authors' units |
| **F007** | Formulas have simple symmetries | exchange symmetry **23 / 57** | shuffled formulas: 9.9 | holds with the authors' units; weak; undecided on QUDT |
| **F006** | Theories are linked by exact limits | 4 links, 3 relations; finder recall **20 / 21** | relabelled copies: 0 | **not reproduced** on QUDT (0 links, 5.1 expected); weakly on the Wikipedia list of Constantin et al. |
| **F003** | No short numerical formula for mass ratios | 0 matches within 3σ | planted recall 95% | negative, with measured power |
| **F004** | Shared forms are domain-specific | 25 cross-domain classes | label shuffle: same count | negative |
| **F001** | ~~Units fix most laws~~ | Feynman **26%** unit-fixed | random sets of quantities: 47.6% | **withdrawn** |

Full statements, caveats and withdrawal reasons: [findings/](findings/README.md). In plain words, with every figure of the earlier README: [docs/history/readme-iter-138.md](docs/history/readme-iter-138.md).

![The ladder of necessity: five rungs from mathematics (pi, zeta values) through symmetry and consistency (forced charges, 3 of 45 mass terms), extremal principles, scales set by couplings, to the 28 free inputs; arrows show the charges moved from free to forced and lambda criticality as a candidate relation](docs/figures/seed-ladder.svg)

*Figure 2. What is fixed by what. Drawn by `scripts/make_figures.py` from numbers copied from the records it names.*

## What is predicted

Fourteen numerical predictions are sealed in [docs/predictions.md](docs/predictions.md): the commit that adds a row is the seal, a row is added and never changed, and a measurement goes in a line under the table. A fifteenth, E15 (the neutrino sector with an empty desert), was sealed in DESSERT. The rows sort into two camps by what they need of the desert:

| Needs an empty desert | Row | Sealed number | Decided by |
|---|:-:|---|---|
| the FOUNDATION in the Standard Model | E1 | top pole mass 170.97 ± 0.48 GeV (measured above it, T = 2.12) | threshold scan of top pairs |
| the same, for the short-distance mass | E14 | m_t(m_t) = 161.44 ± 0.29 GeV | the same scan, converted |
| the same, read for α_s | E2 | α_s(M_Z) = 0.1220 at M_t 172.57 | lattice and collider α_s |
| asymptotic safety of gravity | E5 | Higgs mass 126.3 + 4.1 (m_t − 171.2)/2.1 − … GeV | **came true** (0.59σ); now stands with E1 |
| criticality from inflation | E13 | Hubble rate during inflation from the Higgs couplings | tensor-to-scalar ratio r |
| **Populates the desert, or needs nothing of it** | | | |
| modular flavour symmetry | E6, E7 | ordering, Σm, δ_CP, mixing angles | JUNO, DUNE, Hyper-K, cosmology |
| one modulus and leptogenesis | E8 | normal ordering, δ_CP in [5°, 40°] or [320°, 355°] | JUNO, DUNE, Hyper-K |
| R² inflation, Higgs inflation | E9, E10 | n_s 0.960 to 0.967, r 0.0033 to 0.0048 (E10 also brings a jump of λ_H worth 4 to 15 budgets, DESSERT study P6) | LiteBIRD, CMB-S4-class |
| one new scale for five problems (SMASH) | E12 | axion 50 to 200 μeV | axion searches |
| Koide's lepton triple (post hoc); the cosmological constant | E3, E11 | m_τ = 1776.969 MeV; Ω_Λ/Ω_m up to ≈ 3 | τ threshold scans; measured since 1998 |

How sharp the sealed rows are, in bits (iteration 155 rule): with 14 rows the best case is **+9.85** bits, just under the bar of 10; with α_s known to ± 0.0001 it would be **+10.79** ([iteration 164](docs/iterations/iter-164-report.md)). The row E4 records that no living lead says anything about the neutrino ordering. DESSERT scores the two camps against each other with a rule sealed before any measurement (its study P8).

## Beyond the evidence (yet)

**Stops** means no theory here says what happens; **open** means the work is not done; **not forced** means a count shows the Standard Model does not fix it.

| Region or topic | Standing | What exists now |
|---|---|---|
| Unification of the gauge couplings | fails | the three couplings miss a common point by 77σ in the Standard Model alone (iteration 104); supersymmetric partners at 1 to 3 TeV would meet it and have not been found |
| The desert below the Planck scale | open | the one assumption behind E1, E2, E5, E13, E14; [DESSERT](https://github.com/clickbytes/dessert) computes what each candidate would transfer and which are already excluded |
| The hierarchy v/M_Pl; the cosmological term (123 decades from its natural size) | open | inputs everywhere; relaxation takes v as an input (iteration 162) |
| Number of generations, number of colours | not forced | every odd N_c passes anomaly cancellation; generations are not fixed (iteration 115) |
| Fermion masses and mixing | one survivor | Koide's lepton relation closes to 0.9σ with no mechanism (iteration 119); modular rows E6 to E8 are sealed |
| Neutrino ordering, sum and CP phase | open | E6 predicts the inverted ordering, E7 and E8 the normal one, and E15 takes either with Σm of 0.059 or 0.100 eV; the next measurements decide between them |
| Stability and the Planck regime | stops | the instability scale is 4.5 × 10¹⁰ GeV (iteration 159); what happens at M_Pl is a postulate, not a description |
| Quantum gravity, anything outside the particle content of the Standard Model | not examined | none |

## What was already known

Most of these results have a long history. What this repository adds is measurement: specific counts on specific corpora, each against a stated random baseline, and predictions written down before they are tested.

| Result here | Earlier work |
|---|---|
| units constrain the form of laws | Buckingham (1914), Bridgman (1922): dimensional analysis |
| formulas have symmetries, separability and compositional structure | Udrescu and Tegmark, *AI Feynman* ([arXiv 1905.11481](https://arxiv.org/abs/1905.11481)), whose benchmark is used here |
| statistics of what formulas are made of | Guimerà et al. (2020), the "Bayesian machine scientist" |
| exact limits between theories | Bohr's correspondence principle; the "cube of theories" (Bronstein, Okun) |
| symmetries and conservation laws | Noether (1918) |
| 2π as the natural constant of cycles | Palais, "π is wrong!" (2001) |
| how many units are fundamental | Duff, Okun and Veneziano ([arXiv physics/0110060](https://arxiv.org/abs/physics/0110060)) |
| chance in numerical coincidences | Eddington and Dirac's numerology; Amir, Lemeshko and Tokieda ([arXiv 1603.00299](https://arxiv.org/abs/1603.00299)) |
| the Higgs quartic vanishing near the Planck scale (the FOUNDATION) | Froggatt and Nielsen (1995); Shaposhnikov and Wetterich ([arXiv 0912.0208](https://arxiv.org/abs/0912.0208), 2009); Buttazzo et al. ([arXiv 1307.3536](https://arxiv.org/abs/1307.3536), 2013), whose matching fits and three-loop equations this repository uses |

References without a link are cited from general knowledge and were not rechecked for this page. The searched notes are in [docs/prior-art.md](docs/prior-art.md), a first pass and not a systematic review.

## Chapters

| | Chapter | What it holds |
|:-:|---|---|
| 1 | [Summary](docs/summary.md) | numbered summary of everything established |
| 2 | [The seed as an inverse problem](docs/seed-function.md) | equations, what is already derived, the mass hyperbola, Higgs criticality as a template, ten families of seed functions |
| 3 | [Synthesis](docs/synthesis.md) | the analytic map: what is measured, derived, from memory or hypothesis |
| 4 | [The sealed envelope](docs/predictions.md) | the fourteen rows and every outcome line under them |
| 5 | [FOUNDATION](docs/foundation.md) · [the desert, as chartered here](docs/desert-project.md) | the formula D, the budget and the meter; the work itself continues in [DESSERT](https://github.com/clickbytes/dessert) |
| 6 | [Plan](docs/plan-graph.md) · [whole tree](docs/plan-tree-full.md) | the only live plan, and the whole plan as one generated tree |
| 7 | [Review of the whole project](docs/review-156.md) | omissions, statistics, where to look next |
| 8 | [Framework core](docs/framework-core.md) | how the work runs: one step, weight of results, who decides |

## What is checked

| Area | Where | Check |
|---|---|---|
| Dimensions, canonical forms, Buckingham–Pi, the meter and the atlas | `src/seed/` | `pytest`, 117 tests (two need a GPU and skip without one) |
| Findings F001 to F008 | [findings/](findings/README.md), `experiments/` | each links to a dated script and saved output; each has a control written before the run |
| Running of the Standard Model couplings, three loops, on a GPU or the CPU | `src/seed/rgegpu/`, [docs/compute.md](docs/compute.md) | the CPU path equals the reference; the GPU path equals the CPU path where a GPU answers |
| The documents | `scripts/audit_docs.py` | links, the index, numbering |

These checks verify the code, not the hypotheses.

## Run it

Python 3.11+, SymPy and NumPy; pytest. In PowerShell, from the repository root:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -e '.[dev,latex]'
.venv\Scripts\python.exe -m seed.cli validate
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe scripts/audit_docs.py
```

Each claim links to an iteration report, which points to its dated script and saved output in `experiments/`. To rerun a recent result, for example iteration 164 (the FOUNDATION for the MS-bar top mass): `.venv\Scripts\python.exe experiments/2026-12-07-iter164/short_distance.py`. The GPU engine is built with `src\seed\rgegpu\build.bat`; without it the same calls run on the CPU. More commands: [docs/summary.md](docs/summary.md), `seed.cli --help`.

## How the work is done

```mermaid
flowchart LR
  Q["question<br/>(the owner's, or a lead)"] --> L["literature first<br/>read level recorded"]
  L --> P["plan committed<br/>gates and nulls fixed"]
  P --> R["run<br/>CPU or GPU"]
  R --> G{"gates against<br/>printed numbers"}
  G -- pass --> K["records: probe row,<br/>leads, negatives, plan graph"]
  G -- fail --> N["nothing is read;<br/>the failure is recorded"]
  K --> A["audit + tests"]
  A --> M["pull request, merge"]
  M --> S["sealed row, if a number<br/>was written before its measurement"]
```

- **Plan first.** Every test has its gate and its random baseline written before it is run ([docs/iterations/](docs/iterations/)).
- **Every search is logged**, failures included, in the [probe log](experiments/probes.md) and the [negative-results ledger](docs/negatives.md).
- **A finding needs scope, a survived control and its caveats.** Otherwise it stays in the iteration reports.
- **Outside information ends slow errors.** Of the errors that lived more than five iterations, all were ended by a null, a corpus the project did not write, or a held-out source ([lessons](docs/lessons.md)).

<!-- related:start · generated from the relations registry of clickbytes/clickbytes; do not edit -->
## Related projects

Projects of the same lab that this one continues, uses or is used by. The list is generated from [`relations.toml`](https://github.com/clickbytes/clickbytes/blob/main/relations.toml); the terms are in the [glossary](https://github.com/clickbytes/clickbytes/blob/main/GLOSSARY.md).

| Project | Relation | What it means here |
|---|---|---|
| [DESSERT](https://github.com/clickbytes/dessert) | continued by | A fork by shared history from SEED commit b99c7de, with SEED as a read-only submodule. SEED states the condition; DESSERT studies what it assumes. |
| [Mass Confusion](https://github.com/clickbytes/mass-confusion) | imported by | Reads SEED's rows E1, E12 and E14 as secondary sources (S-0015) and the owner's lambda as the working core of its context. |
| [Quasars](https://github.com/clickbytes/quasars) | spun off as | Started from the owner's question inside SEED and moved to its own repository. |
| [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY) | imported by | Takes SEED's row E1 and the running of the Higgs self-coupling (change 5, the renormalisation scale); its proposition D3 reproduces E1. |
| [HRCM (time-matters)](https://github.com/clickbytes/time-matters) | imported by | Relies on SEED for the change of renormalisation scale (issue 36). |

<!-- related:end -->

## Layout

```text
SEED/
├── README.md                 this page
├── handoff.md                where the work stopped, what waits for the owner
├── findings/                 results with scope, controls, caveats and withdrawals (F001 to F008)
├── docs/
│   ├── predictions.md        the sealed envelope: rows E1 to E14 and their outcome lines
│   ├── seed-function.md      the seed as an inverse problem
│   ├── synthesis.md          what is measured, derived, from memory or hypothesis
│   ├── plan-graph.md         the only live plan; plan-tree-full.md is generated
│   ├── desert-project.md     the charter of what DESSERT continues
│   ├── iterations/           a plan and a report for every iteration (1 to 165)
│   ├── history/              ledgers and earlier versions of pages, including the README of iteration 138
│   └── figures/              header, ladder, seed function (SVG), criticality infographic (PNG)
├── experiments/              dated scripts with their saved output; probes.md logs every search
├── src/seed/                 dimensions, canonical forms, Buckingham–Pi, mining, meter, atlas; rgegpu/ is the GPU engine
├── scripts/                  audit_docs.py, make_figures.py, make_plan_tree.py
├── data/                     source snapshots with provenance (CODATA 2022, PDG 2024, QUDT, Feynman, …)
├── research/                 the owner's independent notes (translated)
└── tests/                    117 tests
```

## Rules

Assumed and derived are kept apart. A negative result is kept and a withdrawal stays on record. A prediction is written before its measurement. Nothing is called new without a literature search that is described. No parameter is introduced only to fit an expected result. Records are not deleted.

## Limitations

The corpora are finite and textbook-oriented, and several formulas may encode one principle. Results depend on grammar, tokenisation and the choice of random baseline. P-values are local to each reported test, not a significance level for the whole programme. The FOUNDATION rows rest on three-loop running with published matching fits, a Planck mass of 1.22 × 10¹⁹ GeV and a top-mass definition (Monte Carlo, pole or MS-bar) that is itself uncertain by about 0.3 GeV; the papers behind the later iterations were read by agents, and the level of each reading is recorded. Earlier documents keep their historical interpretations next to later corrections; see the [critical review](docs/critical-review.md).

## Licence

Public domain. Everything written for this project (text, data and code) is dedicated to the public domain under [CC0 1.0](LICENSE): no rights are claimed, and anyone may copy, change and use it for any purpose without asking. Third-party material keeps its own licence; it is listed in [`CREDITS.md`](CREDITS.md) and marked file by file in [`REUSE.toml`](REUSE.toml).

If you think I deserve a contribution, please put my name somewhere in credits list. That should warm my heart <3

## Related research proposal

[Material time — dimensionless clock sensitivities](docs/material-time.md) describes the proposed comparison and its limits.
