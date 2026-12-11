# Plan graph (2026-12-11, after iteration 203)

The [three-agent decision plan after iteration 223](plan-agents-depth5.md) specifies the active work, the conditions for switching direction and the research responsibilities at depth five.

See the [research map](research-map.md) for lead details and the [handoff](../handoff.md) for execution status.

Grown from [review 156](review-156.md) at the owner's request ("from this a graph plan, a tree, should grow"). It follows the process of [`framework-core.md`](framework-core.md). It replaces `plan.md`, `plan-tree.md`, `roadmap.md` and `next-steps.md`, which are kept as history. After every merge, the node that changed gets its new status here (framework core, step 10).

The whole plan, history included, as one generated tree: [`plan-tree-full.md`](plan-tree-full.md).

Legend: green done · blue live (a lead or a sealed row waiting) · yellow next step the session can run · orange the owner's decision · grey waiting for a measurement · red closed.

```mermaid
flowchart LR
  Q["Is there a short rule behind the free numbers?<br/>no candidate passes the framework (iteration 155)"]:::root

  Q --> A["A · λ and criticality"]:::branch
  Q --> B["B · inflation"]:::branch
  Q --> C["C · flavour and the modulus τ"]:::branch
  Q --> D["D · neutrinos, antimatter, dark energy"]:::branch
  Q --> E["E · the core five"]:::branch
  Q --> F["F · formulas"]:::branch
  Q --> G["G · the desert (project DESERT)"]:::branch
  Q --> X["X · closed branches"]:::branch
  Q --> P["P · process and decisions"]:::branch

  A --> A1["λ drives the others? no<br/>it. 140"]:::done
  A --> A2["near-criticality, lead 41<br/>it. 134"]:::done
  A --> A3["λ = β = 0 at M_Pl<br/>excluded 4.4σ, it. 140"]:::closed
  A --> A4["bare Higgs mass zero<br/>T 4.45, it. 144"]:::closed
  A --> A5["λ = 0 at M_Pl, lead 43<br/>E1: top 170.97 ± 0.48 GeV, it. 146"]:::live
  A --> A6["asymptotic safety 2009<br/>E5 came true, it. 150"]:::done
  A6 --> S8["S8 asymptotic safety as one rule<br/>one relation only, it. 158"]:::closed
  A5 --> S9["S9 intermediate scale ~1e11 GeV<br/>SMASH sealed as E12, it. 159"]:::closed
  D1 --> S9
  S9 --> W5["W5 axion searches<br/>50 to 200 μeV: E12"]:::watch

  B --> B1["R² and Higgs inflation<br/>E9, E10 came true, strained 2σ, it. 154"]:::live

  A5 --> S1["S1 joint prediction of top mass and r<br/>none in print, it. 156"]:::closed
  B1 --> S1
  A5 --> S11["S11 short-distance top mass<br/>E14: m_t(m_t) 161.44 ± 0.29, it. 164"]:::done
  S11 --> W1
  A5 --> W1["W1 top threshold scan"]:::watch
  B1 --> W2["W2 r: LiteBIRD, CMB-S4"]:::watch

  C --> C1["one τ for the leptons<br/>E6, E7, it. 151"]:::live
  C --> R166["Quark flavour RL, it. 166<br/>28,800 textures fail the training gate"]:::done
  R166 --> R167["Synthetic retrieval, it. 167<br/>sector bounds recover all 32 plants"]:::done
  R167 --> R168["Continuous p and q, it. 168<br/>up mass ratios exclude the family"]:::done
  C --> R169["Published permutation texture, it. 169<br/>decay ratio fails"]:::done
  R169 --> R170["Hierarchical branch, it. 170<br/>analytic bound on Vub/Vcb"]:::done
  C --> R171["Cabibbo and atmospheric neutrino mixing, it. 171<br/>E16 awaits an independent beam test"]:::live
  C --> R186["CSD2 tau invariant, it. 186<br/>E17 awaits an independent beam test"]:::live
  C --> R192["Literal quark texture, it. 192<br/>E18 awaits a direct alpha test"]:::live
  C --> R199["Shared vectorlike catalogue, it. 199<br/>joint fits found"]:::done
  R199 --> R202["Matching-phase continuation, it. 202<br/>paused before execution"]:::owner
  R186 --> R203["Reciprocal CSD2 root, it. 203<br/>atmospheric gate fails"]:::done
  C --> C2["lead 48 symmetric points<br/>τ near i, λ, θ, Λ near zero"]:::live
  C --> S4["S4 lead 42 spectral seed<br/>against τ, in bits"]:::owner
  C1 --> S3["S3 NuFIT 6.0 table 1<br/>outcome lines, it. 161"]:::done
  C2 --> S2["S2 census of symmetric points<br/>no measure; E13 sealed, it. 163"]:::closed
  S2 --> W2
  C1 --> W4["W4 JUNO ordering<br/>DUNE, Hyper-K δ"]:::watch

  D --> D1["lead 46 antimatter numbers<br/>E8 leptogenesis, it. 153"]:::live
  D --> D2["lead 45 Σm and dark energy"]:::live
  D1 --> W4
  D2 --> W3["W3 DESI, Euclid<br/>is dark energy constant?"]:::watch
  D --> S10["S10 consistency of sealed rows<br/>not one picture, it. 160"]:::closed
  S10 --> S5

  E --> E1["core five, three shapes<br/>it. 148, 152"]:::done
  E --> S7["S7 relaxation for v/M_Pl<br/>v is an input, it. 162"]:::closed

  G --> G0["charter: one budget, B = 0.0019<br/>meter D = +0.009 ± 0.005, it. 165"]:::done
  G --> P2["P2 engine with scalar, heavy neutrinos, jump<br/>three printed gates"]:::todo
  P2 --> P3["P3 the map of the desert"]:::todo
  P2 --> P7["P7 the meter, registered before W1"]:::todo
  P3 --> P4["P4 dark matter against the budget"]:::todo
  P3 --> P5["P5 neutrinos; candidate row E15 (νMSM)"]:::todo
  P3 --> P6["P6 inflation jumps, the Planck end"]:::todo
  P4 --> P8["P8 the two camps in bits"]:::todo
  P5 --> P8
  P7 --> W1
  P6 --> S5
  G --> W6["W6 Higgs self-coupling<br/>HL-LHC, to about 30%"]:::watch
  A5 --> G

  F --> F1["F005 to F008 known physics<br/>F001 withdrawn, F003, F004 negative"]:::done
  F --> S6["S6 iteration 139<br/>F005 nulls at 5,000 draws"]:::owner

  X --> X1["numerology, M6<br/>stopping rule"]:::closed
  X --> X2["SEED-01, 02<br/>p 0.434, it. 142"]:::closed
  X --> X3["SEED-03 one scale<br/>citation 1991"]:::closed
  X --> X4["SEED-04, SEED-08<br/>Λ5, it. 115"]:::closed
  X --> X5["SEED-10 candidate on known numbers<br/>−8.15 bits, it. 155"]:::closed
  X --> X6["scale-dependent law of electromagnetism<br/>owner's concept H3, q < 1e-15, it. 157"]:::closed

  P --> P1["framework core, review 156"]:::done
  P --> S5["S5 the form of SEED-10"]:::owner
  P --> P2["name, visibility,<br/>QUDT report"]:::owner

  classDef root fill:#1f2328,color:#ffffff,stroke:#1f2328
  classDef branch fill:#ffffff,color:#1f2328,stroke:#1f2328,stroke-width:2px
  classDef done fill:#d9f2d9,color:#1f2328,stroke:#2e7d32
  classDef live fill:#dbe9ff,color:#1f2328,stroke:#1f5fbf
  classDef todo fill:#fff3c4,color:#1f2328,stroke:#b58900
  classDef owner fill:#ffe0c2,color:#1f2328,stroke:#d9480f
  classDef watch fill:#eeeeee,color:#1f2328,stroke:#777777
  classDef closed fill:#f8d7da,color:#1f2328,stroke:#a61e2b
```

## Node cards (open nodes only)

| node | what | done when | records it writes | who |
|---|---|---|---|---|
| S1 | **closed by citation (iteration 156)**: no paper ties r to the top mass alone; r is set by ξ, free near criticality. E12 not sealed | done | iteration 156, probe 195, negative | session |
| S2 | **closed by citation (iteration 163)**: no census with a null exists in print and none can decide the lead (no measure on parameter space; the prior sets the verdict); not run. The testable form, self-organised localisation, is sealed as E13 (r ≈ 10⁻⁸), exclusive with E9, E10, E12 on r (W2) | done | iteration 163, probe 202, E13, negative | session; the owner may still ask for the census under named priors |
| S3 | **done (iteration 161)**: no neutrino row killed; E6's δ on the inverted-ordering best fit, its ordering disfavoured (Δχ² 6.1) with the atmospheric data; E7 fits that analysis; E8's window [5°, 40°] outside 3σ with it, [320°, 355°] outside 1σ | done | iteration 161, probe 200, outcome lines | session |
| S4 | the spectral seed (iteration 131 plan) against one modulus τ, by the bit rule of iteration 155 | net bits for both | plan, report | owner says "run" |
| S5 | the form of SEED-10; since iteration 160 it must name Higgs inflation (not R²) and carry E8's correction to E1; since iteration 164 E14 can stand in for E1 (the same condition, 40% sharper); since iteration 165 it must also assume that Higgs inflation's jump at M_P/ξ is below the budget of 0.0019 (it is free and 4 to 15 times larger in the paper's examples) | owner accepts, changes or rejects it | `lambda-verdict.md` §3 | owner |
| S6 | rerun the F005 nulls with 5,000 draws | the F005 row of `report.md` has a p-value | report | owner says "run" |
| S7 | **closed by citation (iteration 162)**: relaxation takes v as an input (free parameters, one chosen to give 246 GeV) and stops below about 10⁹ GeV, so it does not address v/M_Pl | done | iteration 162, probe 201, negative | session |
| S8 | **closed by citation (iteration 158)**: asymptotic safety fixes one relation (λ ≈ β_λ ≈ 0: rows E5, E1); the hypercharge coupling and the bottom mass are fitted, the top mass is not converged | done | iteration 158, probe 197, negative | session |
| S9 | **closed (iteration 159)**: SMASH sealed as row E12 (axion 50 to 200 μeV, n_s 0.962 to 0.966, r ≳ 0.004, ΔN_eff ≈ 0.03); the instability scale at today's inputs is 4.5 × 10¹⁰ GeV, inside SMASH's window by the model's construction (v_σ fitted to dark matter, stability threshold free); W1 decides E1, not SMASH | done | iteration 159, probe 198, E12, negative | session |
| S10 | **closed by citation (iteration 160)**: E8 × E9 excluded as written (reheating), E8 × E10 marginal, E8 × E12 exclusive; E8 lowers E1's top mass by at least 0.02 to 0.40 GeV; the swampland link excludes every Majorana row; E1 × E12 compatible. SEED-10 holds together only with Higgs inflation at high reheating and E1 corrected for E8 | done | iteration 160, probe 199, consistency note in `predictions.md`, negative | session |
| S11 | **done (iteration 164, the owner's question)**: the condition of E1 stated for the MS-bar mass m_t(m_t), without the 0.3 GeV measured-to-pole term: 161.44 ± 0.29 GeV, sealed as E14; best case +9.85 bits with 14 rows, 10.79 if α_s is known to ± 0.0001 | done | iteration 164, probe 203, E14, outcome line under E1 | session |
| P1 to P8 | project DESERT ([`desert-project.md`](desert-project.md), iteration 165): is the gap between the top mass and the Planck scale empty enough for the λ rows? P1 ledger of residents; **P2 the engine with a scalar, heavy neutrinos and a jump, gated on three printed results (next)**; P3 the map; P4 dark matter; P5 neutrinos and the candidate row E15; P6 inflation and the Planck end; P7 the meter, registered before W1; P8 the two camps in bits | each package: its plan's gates pass and its output is recorded | plan, script, report per package; lead 49 | session |
| W6 | the Higgs self-coupling at HL-LHC (to −26% / +29%): closes only the grossest loophole of the desert (one budget is 1.5% of λ) | an outcome line under lead 49 | `leads.md` | world |
| W1 to W5 | measurements that decide sealed rows | an outcome line under a row | `predictions.md` | world |

## Order

S1 is closed (iteration 156): no joint relation exists in print, so the envelope stays at most +9.6 bits. S8 is closed (iteration 158): asymptotic safety gives one relation, already rows E5 and E1. S9 is closed (iteration 159): SMASH sealed as E12; the coincidence of scales is an input. S10 is closed (iteration 160): the rows do not form one picture; with 12 rows the best case is +9.4 bits. S3 is done (iteration 161): outcome lines under E6 to E8, no row killed. S7 is closed (iteration 162): relaxation takes v as an input. S2 is closed (iteration 163): a census cannot decide lead 48; its testable form is sealed as E13. S11 is done (iteration 164, the owner's question): the condition of E1 stated for m_t(m_t) is 40% sharper and sealed as E14; with 14 rows the best case is +9.85 bits, and a better α_s would carry it past 10. Iteration 165 (the owner's question) opens branch G, project DESERT: the desert as one budget, with the top mass as its meter. **Next for the session: P2** (in the fork `dessert`, see the note in [`desert-project.md`](desert-project.md)), then P3 and P7, then P4 to P6, then P8. S4 to S6 wait for the owner, W1 to W6 for measurements. The W nodes need no work until a result appears; when one does, it opens one iteration, plan first.
