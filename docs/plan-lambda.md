# Branch Λ: the Higgs quartic as the critical boundary of the Standard Model (plan, 2026-12-07)

**Status (updated the same day).** Steps Λ0 (in part), Λ1, Λ2, Λ3, Λ4, Λ5 (by citation) and Λ6 are done: see [`lambda-verdict.md`](lambda-verdict.md), iterations 140 and 141. The text below is the plan as written before the runs. **Original status.** A plan, not a result. Written at the owner's request after they showed a redrawn version of the iteration-134 figure titled "λ as the main parameter". The branch turns that idea into hypotheses that can fail, orders the work as a tree, and fixes for each step the question, the instrument check, the gates and the reading of every outcome. Each step becomes an iteration with the next free number and its own plan file, committed before its run; this page does not replace those plans. Steps are numbered Λ0 to Λ6 here so that they do not collide with iteration numbers held by other sessions.

In this branch λ means the Higgs quartic λ_H of `V(H) = -μ²|H|² + λ|H|⁴`. The seed λ of [`seed-function.md`](seed-function.md) is a different object; whether the seed can be identified with λ_H is the question of the branch, not its assumption (hard rule 1 of [`methodology.md`](methodology.md)).

## 1. Where it starts

- Iteration 134 ([report](iterations/iter-134-report.md), lead 41): with three-loop running, the measured point gives λ(M_Pl) = -0.0106 and β_λ(M_Pl) = +0.00017; a random (M_t, M_h) is as close to criticality in 1 of 830 to 1 of 4,000 draws under two registered priors. λ(M_Pl) = 0 needs M_t = 170.8 GeV against 172.57 ± 0.29; λ = β = 0 needs M_t = 174.3 and M_h = 132.0 GeV against 125.20 ± 0.11. Not blind.
- The redrawn figure adds a causal chain, "SEED(λ) → symmetry → fields → interactions → mass → vacuum structure". A coupling is defined inside a theory whose fields and symmetry are already given, so the chain cannot be tested as written. Its operational part can: does λ set the other couplings?
- A check run in the conversation on 2026-12-07 with `rge134.py` (scratch script, not in the repository; it becomes step Λ1): setting λ(M_t) from 0.126 to 0 moves g1, g2, g3 at M_Pl by about 0.0001% and y_t by 0.13%; raising y_t(M_t) by 1% doubles λ(M_Pl) (-0.0106 to -0.0212); raising g3 by 1% moves it by 47%. In the running, the other couplings set λ; λ barely sets them. These numbers were seen before this plan; Λ1 is therefore not blind.

## 2. The hypotheses, in the order of what they claim

| id | wording | status before the branch | step |
|---|---|---|---|
| H-Λ0 | λ determines the other couplings of the Standard Model (the operational form of "λ generates the rest") | contradicted by the structure of the beta functions: λ enters the top-Yukawa running from two loops and the gauge running from three | Λ1 |
| **H-Λ1** | **λ is not a free input: at the Planck scale it sits at the critical point λ(M_Pl) = 0, the other couplings being given** | lead 41; prediction M_t = 170.8 GeV, tension with the measured top mass not yet computed with a full budget | Λ2 |
| H-Λ2 | the strong form: λ(M_Pl) = 0 and β_λ(M_Pl) = 0 (Froggatt and Nielsen 1995) | the doubly critical point is 6.8 GeV above the measured Higgs mass | Λ2 |
| H-Λ3 | several independent boundary conditions hold at the Planck scale at once (λ = 0, the vanishing of the bare Higgs mass, and others in the literature) | not computed in this repository | Λ4 |
| H-Λ4 | all couplings are functions of λ along the running (reduction of couplings, Zimmermann 1985), so λ is the one parameter | every published Standard-Model reduction missed the measured masses (section 4) | Λ5 |

**The registered wording, if the branch keeps one hypothesis.** H-Λ1: *the Higgs quartic is fixed by the condition λ(M_Pl) = 0, given the gauge couplings and the top Yukawa. Then the Higgs mass is an output, and at the measured M_h and α_s the top pole mass must be 170.8 GeV (uncertainty fixed in Λ2). The other 26 inputs are untouched. The hypothesis is falsified when a direct measurement of the top pole mass excludes the predicted value at five standard deviations of the full budget.*

**What H-Λ1 does not say.** It does not say that λ produces the gauge symmetry, the fields, the interactions or the fermion masses. If it holds, λ is the first input that becomes an output, at most one of 28 inputs and about 10 to 12 of the 263 bits of the information budget. In the language of [`seed-function.md`](seed-function.md) it is SEED-05, "a common critical point", made concrete.

## 3. The tree

```mermaid
graph TD
  R[root: is lambda a free input or a boundary condition?] --> L0[Λ0 read the sources, freeze the lists and the numbers]
  L0 --> L1{Λ1 who sets whom: sensitivity of the running}
  L1 -- lambda does not set the others --> N0[H-Λ0 recorded as not supported]
  L1 -- lambda sets the others --> BUG[instrument suspected first: contradicts the known beta functions]
  L0 --> L2{Λ2 full error budget for lambda at M_Pl = 0}
  L2 -- below 2 sigma for one top-mass definition --> W[H-Λ1 alive: registered prediction on the watch list]
  L2 -- 2 to 5 sigma for all --> S[H-Λ1 strained: decided by a direct pole-mass measurement]
  L2 -- above 5 sigma for all --> X1[H-Λ1 rejected at M_Pl; H-Λ2 with it]
  L2 --> L3[Λ3 strong form H-Λ2 read from the same budget]
  W --> L4{Λ4 several conditions at one scale; needs the owner to open it}
  S --> L4
  L4 -- beyond chance under both priors --> L41[lead 41 strengthened]
  L4 -- not beyond chance --> L42[the coincidences are one coincidence counted twice]
  L0 --> L5{Λ5 reduction with lambda: replication; run or close by citation}
  L5 -- no solution near the measured masses --> X4[H-Λ4 closed in the Standard Model]
  N0 --> L6[Λ6 synthesis: bit ledger, corrected figure, report]
  X1 --> L6
  L41 --> L6
  L42 --> L6
  X4 --> L6
```

Λ1 and Λ2 do not depend on each other. Λ4 needs Λ2 (it uses the same budget) and an explicit opening by the owner (section 6). Λ5 depends only on Λ0.

## 4. Prior art (read before the plans of Λ1 to Λ5)

| source | what it says, and at which level it was read | bears on |
|---|---|---|
| Froggatt and Nielsen 1995, hep-ph/9511371 | λ = β = 0 at M_Pl gives M_t = 173 ± 5, M_h = 135 ± 9 GeV (abstract) | H-Λ2 |
| Shaposhnikov and Wetterich 2009, arXiv 0912.0208 | asymptotic safety of gravity gives M_h ≈ 126 GeV (abstract) | H-Λ1 |
| Holthausen, Lim and Lindner 2012, arXiv 1112.2415 (JHEP 02 (2012) 037) | a list of Planck-scale boundary conditions for λ, each turned into a Higgs mass; λ(M_Pl) = 0 gave M_h = 127 ± 5 GeV with the inputs of the time (search summary only) | H-Λ1, the list of Λ4 |
| Hamada, Kawai and Oda 2013, arXiv 1210.2538 (PRD 87, 053009) | the bare Higgs mass vanishes at about 1e23 GeV for M_t = 173 GeV, and near M_Pl for M_t ≈ 170 GeV (search summary only) | H-Λ3 |
| Buttazzo et al. 2013, arXiv 1307.3536 | read in iteration 134 (section 4, table 3, eqs. 59-61, appendix B); the instrument reproduces their λ(M_Pl) | all |
| Steudtner 2024, arXiv 2412.09241 (SciPost Phys. Proc. 18, 027) | the decision on stability depends on which top mass is used: the cross-section mass 172.4(7) GeV is about 1.9σ from stability, the ATLAS+CMS combination 172.52(33) GeV about 4.3σ, before a 0.5 GeV scheme uncertainty (search summary only) | Λ2 |
| Sibold, Kubo, Heinemeyer, Mondragón, Piguet, Zimmermann and Zoupanos 2014, arXiv 1411.7155 | review, section 3 read on 2026-12-07: the Standard-Model reduction takes α_s as the primary coupling; Kubo, Sibold and Zimmermann 1985 found m_H = 61, m_t = 81 GeV (one loop, three generations); the 1991 refinement 98.6 ± 9.2 and 64.5 ± 1.5 GeV, "inconsistent with the experimental observations" | H-Λ4 |
| Tracas, Tsamis, Vlachos and Zoupanos 2011, arXiv 1111.6199 | read on 2026-12-07: λ tied to the U(1) coupling, λ = c1 α1, c1 = 1.395 at two loops; Higgs pole mass about 155 GeV | H-Λ4: the published reduction closest to "λ as the parameter" |
| Ananthanarayan and Pasupathy 2001, hep-ph/0104286 | read on 2026-12-07: λ/g_t² independent of scale gives a Higgs pole mass of 154 GeV (one loop) and 148 GeV (two loops) with M_t = 174 GeV | H-Λ4 |
| Giudice, McCullough and You 2021, arXiv 2105.08617; Kartvelishvili, Khoury and Sharma 2020, arXiv 2003.12594 | mechanisms that would make near-criticality expected rather than accidental (self-organised localisation during inflation; a self-organised critical multiverse) (abstracts) | why, if H-Λ1 holds; no step computes them |

Search summaries are not reading; every number above marked "search summary" or "abstract" is read at the source in Λ0 before it is used.

## 5. The steps

### Λ0. Sources and frozen inputs (no computation)

- Λ0.1 Read at the source: Holthausen, Lim and Lindner (the full list of conditions and how each is evaluated), Hamada, Kawai and Oda (the bare-mass condition, its loop order), Steudtner (the table of top masses and thresholds), the error discussion of Buttazzo et al. (eq. 59 and the theory uncertainty of the matching), Froggatt and Nielsen 1995 in full.
- Λ0.2 Freeze the inputs with sources: the top-mass definitions (PDG direct average, PDG cross-section value, ATLAS+CMS combination) with their uncertainties and the scheme uncertainty; α_s(M_Z); M_h; the theory uncertainty of the matching.
- Λ0.3 Freeze the scale: M_Pl = 1.22e19 GeV as in iteration 134 (primary); the reduced Planck mass 2.44e18 GeV described, not gated.
- Done when: a section of the Λ2 plan lists every frozen number with its source and read level.

### Λ1. Who sets whom (H-Λ0)

- Question: does the value of λ at M_t determine the other couplings at M_Pl?
- Measure: the 5 × 5 matrix of responses, the change of each coupling at M_Pl per change of each coupling at M_t, at one, two and three loops; and the removal test, λ(M_t) set to 0.
- Controls: the reverse column (y_t and g3 acting on λ) must be large, or the instrument is blind; a planted toy flow in which λ enters the one-loop gauge running must be detected.
- Gate L1-G1: when λ(M_t) is set to 0, every other coupling at M_Pl changes by less than 1%.
- Reading fixed in advance: met → H-Λ0 is recorded in [`negatives.md`](negatives.md) as not supported, with the numbers; not met → the instrument is suspected first, because it would contradict the published beta functions (a result against the known case is a bug until shown otherwise).
- Not blind: the numbers of section 1 were seen first. The step records a structural fact; it is not a finding.

### Λ2. The full error budget of λ(M_Pl) = 0 (H-Λ1)

- Question: how many standard deviations separate the measured top mass from the top mass that makes λ(M_Pl) = 0, with every known uncertainty?
- Instrument check before the plan: the stability bound of Buttazzo et al. and the thresholds in Steudtner's table reproduced within 0.2 GeV (values from Λ0).
- Budget: experimental M_t; the scheme uncertainty between the measured top mass and the pole mass; α_s; M_h; the theory uncertainty of the matching. Each enters through the derivative of the critical top mass with respect to it, computed by the instrument.
- Statistic: T = (measured M_t - critical M_t) / total uncertainty, for each top-mass definition of Λ0.2.
- Reading fixed in advance: T < 2 for at least one definition → H-Λ1 alive; the critical top pole mass with its uncertainty goes to the watch list (E.6a of [`plan-tree.md`](plan-tree.md)) as a registered prediction. 2 ≤ T ≤ 5 for all → strained; decided by a direct measurement of the pole mass. T > 5 for all → H-Λ1 rejected at M_Pl, recorded in `negatives.md`.
- Described, not gated: T at the reduced Planck mass; the scale at which λ = 0 for each definition.
- Prior art: Steudtner 2024 made this comparison for the stability bound. The step replicates it for λ(M_Pl) = 0 with an instrument the repository controls; agreement is the expected outcome.

### Λ3. The strong form (H-Λ2), from the same budget

- The doubly critical point (174.3, 132.0 GeV) against the measured (172.57, 125.20) with the Λ2 uncertainties and the theory uncertainty of the predicted M_h.
- Reading fixed in advance: beyond 5σ → H-Λ2 recorded as excluded, with Froggatt and Nielsen's 135 ± 9 GeV beside it. No separate run.

### Λ4. Several conditions at one scale (H-Λ3); needs the owner to open it

- Question: do independent Planck-scale conditions pick the same point of the (M_t, M_h) plane, more often than chance? Hamada, Kawai and Oda's bare mass vanishes at M_Pl for M_t ≈ 170 GeV, and λ(M_Pl) = 0 asks for 170.8 GeV: two conditions near one top mass.
- The list of conditions is taken whole from Holthausen, Lim and Lindner and Hamada, Kawai and Oda, and frozen before any is evaluated. No condition is added after seeing a value.
- The conditions all depend on y_t, so they are correlated by construction. The null must carry that correlation: the same conditions evaluated on random (M_t, M_h) under the two priors of iteration 134.
- Gate: p < 0.01 under both priors, as in iteration 134.
- Reading fixed in advance: met → lead 41 strengthened ("the Planck point is special in more than one way"); not met → the coincidences count as one, recorded.
- Why it needs the owner: it counts coincidences among inputs, which the stopping rule (report, section 6) closes unless opened. The case for opening: a frozen list from the literature with a mechanism behind each condition, not a search over formulas.

### Λ5. Reduction of couplings with λ (H-Λ4): replication; run or close by citation

- Question: is there a solution of the reduction equations in which the couplings are functions of λ and the measured masses are reproduced?
- Prior art already answers it for the published cases: 61 and 81 GeV (1985), 64.5 and 98.6 GeV (1991), a Higgs mass of 155 GeV for λ tied to α1 (2011), 148 to 154 GeV for λ/g_t² constant (2001). None is 125 GeV.
- If run: replicate Tracas et al. (λ = c1 α1) with the three-loop instrument; gate: their c1 and Higgs mass reproduced within their stated accuracy; then the Higgs mass at today's inputs.
- Reading fixed in advance: no solution within 3σ of the measured masses → H-Λ4 closed in the Standard Model and added to the closed branches of `plan-tree.md`; a solution within 3σ → an outside reader checks it before anything is written.
- **DECISION (owner)**: run the replication, or close H-Λ4 by citing the review. The default is to close by citation.

### Λ6. Synthesis

- The bit ledger: how many inputs each surviving condition removes, and how many bits that is, against the 263-bit budget.
- The figure: the iteration-134 figure redrawn as "λ: free input or boundary condition?", with the strong form marked excluded, H-Λ1 with its tension from Λ2, the caveats and the sources kept. The causal chain of the redrawn figure is not used.
- Updates: lead 41, the watch list, [`report.md`](report.md), [`summary.md`](summary.md), the outside-reader packet.

## 6. Rules for the branch

- The rules of section 0 of [`plan-tree.md`](plan-tree.md) hold on every step: plan before run, nulls built like the target, every search in `experiments/probes.md`, nothing in `findings/` without an outside step (rule 16), audit and tests before every merge, a status for the owner in Polish after each step.
- Stopping rule ([`report.md`](report.md), section 6): Λ1, Λ2, Λ3 and Λ5 test written conditions or replicate published ones and do not search the inputs. Λ4 counts coincidences and runs only if the owner opens it.
- Iteration and probe numbers are agreed with the other session working in the repository before each step starts.
- Order by default: Λ0, then Λ1 and Λ2 (in either order), Λ3, Λ6; Λ4 and Λ5 on the owner's word.
