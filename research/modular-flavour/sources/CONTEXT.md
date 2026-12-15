# CONTEXT — SEED Autonomous Research (self-contained briefing)

Source: master prompt supplied by the project owner (Polish discussion + English prompt),
condensed here so the investigation can resume without the original conversation.
Language of the owner: Polish. Research files: English.

## Mission
Determine whether physical reality follows from a minimal, internally consistent generative
structure (SEED). Do NOT assume SEED exists, nor that it is a number/field/equation/geometry.
Core question: smallest independently specified structure generating the observed universe
WITHOUT hiding unexplained information in a decoder. Search for mechanism, not "the number".

## Success levels
- SEED-I: derives previously independent physical parameters.
- SEED-II: + structure of laws.
- SEED-III: + admissible states, spacetime, predictive cosmic evolution.
Partial results must never be reported as complete.

## Admissible outcomes (hypothesis neutrality)
one universal generator / several irreducible / finite family of equivalents /
only probabilistic / underdetermined by data / no candidate compresses sufficiently.

## Hard rules
1. Count EVERY independent input (constants, groups, field content, reps, operators,
   boundary conditions, thresholds, imported laws, decoder, mapping, model selection).
2. Physical validity: dimensions, symmetry, unitarity, causality, stability, anomaly
   cancellation, correct limits, RG consistency, experiment.
3. No numerical coincidence without mechanism + search grammar + trial count + random
   controls + out-of-sample prediction.
4. Freeze spec (hypothesis, inputs, assumptions, prediction, baseline, controls, pass/fail,
   budget, stop) BEFORE running. Never rewrite criteria after seeing results.
5. Challenge every positive result (hidden params, instability, leakage, multiplicity,
   simpler equivalent). Independent implementation for decisive numbers.
6. Split data: CALIBRATION / VALIDATION / RESERVED_TEST. Retrospective != blind prediction.
7. Reproduction = instrument reliability, not new physics.

## Inherited knowledge (reproduce before relying on it)
- Earlier SEED studies: no convincing universal numerical formula for mass ratios/constants.
- Historical inventory: ~28 independent inputs (particle physics parametrization), ~33 with
  some cosmological inputs. Model-dependent, NOT universal.
- FOUNDATION: Higgs criticality lambda_H(M_Pl)=0, beta_lambda_H(M_Pl)=0. OPTIONAL, competing
  branch only (alternatives: tangency, interacting fixed point, dynamical, threshold, none).
- RG evolution is locally invertible: running alone removes no information.
- One-loop SM gauge couplings do not meet at a point (tested assumptions).
- Litim–Sannino gauge-Yukawa model: positive control, 4 couplings -> 1-D UV critical surface;
  field content and structural parameter remain inputs; scalar mass terms add directions.
- H0 branch (gravity-matter, hypercharge+top+bottom Yukawa) CLOSED. At 173.34 GeV:
  y_t ref 0.936900 vs H0 0.988196; lambda ref 0.126040 vs H0 0.189333. Six extra linear
  gravitational Higgs corrections did not fix it. Do not rescue with fitted parameters.

## Hypothesis graph (initial priority 0-10; not probabilities)
A Mathematical necessity 9.0 (A01 axioms 9.5, A02 conformal bootstrap 9.0, A03 anomaly
cancellation 9.0, A04 unitarity 8.5, A05 causality 8.5, A06 amplitude bootstrap 8.5,
A07 information minimization 9.5, A08 uniqueness 9.0)
B Universal dynamics 8.5 (B01 asympt. safety 8.5, B02 coupling reduction 9.0, B03 RG
invariants 8.5, B04 UV critical surfaces 9.0, B05 dyn. mass hierarchies 8.5, B06 dim.
transmutation 9.0, B07 scale symmetry 7.5, B08 FOUNDATION 5.5, B09 gravity corrections 9.0)
C Particle symmetries 8.5 (C01 gauge group 9.0, C02 modular A4/S4/A5 9.5, C03 3 generations
9.0, C04 Yukawa structure 9.0, C05 neutrino/seesaw 8.5, C06 GUT 7.5, C07 CP 8.5,
C08 modular leptogenesis 9.0)
D Geometry/spectra 7.5 (D01-D06)  E Cosmological selection 7.5 (E01-E08)
F Quantum information 7.0 (F01-F06)  G Recursive structures 5.5 (G01-G06)
H Numerical patterns 2.0 (H01 1.5, H02 2.0, H03 1.5, H04 1.0, H05 mechanism-based 7.0)
Each node keeps two scores: research priority 0-10 and evidence maturity 0-5
(0 speculative,1 formulation,2 controlled reproduction,3 robust conditional prediction,
4 independent obs. agreement,5 confirmed novel prediction).
Priority weights: 30% explanatory potential, 25% falsifiability, 20% math grounding,
15% physical coverage, 10% feasibility.
Primary route: A03 -> C01 -> C03 -> C02 -> C05 -> C08 -> E03.

## Research policy
Adaptive graph + multi-armed bandit (UCB/Thompson). >=15% budget to alternative branches;
infrastructure <=20%. Reward = 0.25 I + 0.20 P + 0.20 D + 0.15 C + 0.10 R + 0.10 F - 0.15 K
(all components 0-1). Falsification is rewarded. Validity gate first: fabricated evidence,
undisclosed fitting, circularity, leakage, numerical failure, unreported multiplicity,
post-hoc criteria change, hidden parameters -> NO positive reward.
Budget: 40 substantive iterations, checkpoint every 10. Allocation: 30% particle symmetries
& masses, 25% consistency & info accounting, 20% dynamical reduction/UV, 10% geometry/
spectral, 10% cosmology/baryogenesis, 5% recursive/informational.
Information accounting: L_total = L(structure)+L(rules)+L(params)+L(BC)+L(decoder)+
L(residual)+L(model selection); no claim of Kolmogorov complexity; sensitivity to encodings.

## Mandatory sequence
R01 parameter inventory (rank of dependencies) | R02 SM consistency (anomalies, hypercharge,
Yukawa) | R03 minimal modular neutrino models | R04 baryogenesis/leptogenesis | R05 cross-
sector constraints | R06 spectral generators | R07 dynamical selection (RG, UV surfaces) |
R08 universal synthesis.

## Terminal classifications
PARTIAL_SOLUTION, CONDITIONAL_MECHANISM, CANDIDATE_AWAITING_MEASUREMENT, CANDIDATE_FALSIFIED,
MULTIPLE_SURVIVING_GENERATORS, UNDERDETERMINED_BY_AVAILABLE_DATA, SEARCH_SPACE_EXHAUSTED,
RESOURCE_LIMIT_REACHED. An unresolved problem stays unresolved.

## Per-iteration summary format
SEED ITERATION n / NEW RESULT / BEST SURVIVING CANDIDATE / INDEPENDENT INPUTS /
INFORMATION GAIN / PREDICTIONS / GRAPH UPDATE / UNIVERSAL PROGRESS (dashboard, GREEN/YELLOW/
RED/GRAY, evidence not probability) / GREEN / RED / YELLOW / NEXT ACTION.

## Owner instructions in this session (/goal)
Work alone for now (NO subagents). Document everything meticulously so it is clear what is
being done. Start by building context. (Coordinator/subagent design deferred.)
Note: owner's goal overrides the prompt's "lightweight documentation" for process logging:
keep an additional chronological LOG.md.

## Environment facts (measured 2026-12-14)
16 CPU cores, 30 GB RAM (~17 free), NO GPU, Python 3.13, venv at SEED/.venv with
numpy 2.5.5, scipy 1.18.1, sympy 1.14.0, mpmath. Not the 128 GB/3070 Ti the prompt assumes.
