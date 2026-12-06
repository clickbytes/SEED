# Next steps: a graph of possibilities

> **Status (2026-12-07):** The graph of possibilities written after pass one. Most nodes were executed, narrowed or dropped; what happened to each is in [timeline.md](timeline.md) and [summary.md](summary.md). Not a to-do list.


**Written 2026-12-06**, after the first pass (`plan.md`, `verdicts.md`).
Replaces nothing; `plan.md` stays as the record of pass one.

## 0. Core or FAFO?

Both, with a rule. The core is what makes any finding trustworthy; FAFO is
where findings come from. Run them as a **portfolio, not a choice**:

| Share of effort | What | Why |
|---|---|---|
| ~55% | **Core**: hygiene, positive controls, ATLAS composition | the instrument is only as good as its false-negative rate, and ATLAS is the only line with no verdict yet |
| ~30% | **FAFO lab**: time-boxed wild probes, each through the probe protocol | cheap, can fail loudly, and is where an unexpected structure would show |
| ~15% | **Literature and write-up** | turns "not found" into "not found anywhere", and makes the negatives citable |

FAFO is allowed anything except two things: skipping the probe record, and
promoting a lead to a claim without confirm-mode data. Every FAFO probe gets
a **box** (a fixed number of tries or hours) before it starts.

The honest state of the core: the strong hypothesis (one seed) is not
supported, formula-level ZIP is finished in spirit, and what remains is an
instrument, a ledger and one unexplored line (ATLAS). "Pull the core" mostly
means **calibrate the instrument and test ATLAS**.

## 1. The graph

```mermaid
graph TD
  NOW([now: instrument built, verdicts written]) --> A0

  subgraph A[A. Core hygiene - cheap, certain]
    A0[A0 commit + tag v0.1] --> A1[A1 held-out split of corpus]
    A0 --> A2[A2 PDG values into ledger]
    A0 --> A3[A3 audit 20% of corpus against textbooks]
    A1 --> A4[A4 meter and analogy ranked on train only]
  end

  subgraph P[P. Positive controls - does the instrument see real structure?]
    P1[P1 rediscover Balmer / Rydberg]
    P2[P2 rediscover Gell-Mann-Okubo mass formula]
    P3[P3 plant a law in noise, measure recall]
    P4[P4 Titius-Bode as a negative control]
  end
  A0 --> P1
  A0 --> P2
  A0 --> P3
  P1 --> PG{P-gate: recall high, false alarms low?}
  P2 --> PG
  P3 --> PG
  P4 --> PG
  PG -- yes --> B0
  PG -- no --> PX[PX fix the instrument first]
  PX --> PG

  subgraph B[B. ATLAS - composition, the unexplored core]
    B0[B0 integer targets: magic numbers, shell closures] --> B1[B1 non-additive operator v1: shell model]
    B0 --> B2[B2 EFT / RG baseline for the same targets]
    B1 --> B3[B3 add bonding geometry: diamond vs graphite]
    B3 --> B4[B4 add order: iron above and below Curie]
    B1 --> BG{B-gate: beats additive and B2 on held-out objects?}
    B2 --> BG
    B4 --> BG
    BG -- yes --> B5[B5 cross-scale transfer, then stage 9]
    BG -- no --> BN[BN write the negative: composition needs more than this signature]
  end

  subgraph D[D. Constants forensics]
    D1[D1 residual hunter: near-compositions in the ledger] --> D2[D2 does a residual track a missing input?]
    D3[D3 scale-aware ledger: values with energy and scheme]
    D3 --> D4[D4 re-test unification and Koide at a common scale]
    D5[D5 co-variation bounds: alpha, mu, g_p drift] --> D6[D6 constraints on any composition]
    A2 --> D3
    A2 --> D1
  end

  subgraph F[F. FAFO lab - boxed wild probes]
    F1[F1 anthropic null: all 26 inputs vs a broad prior]
    F2[F2 shared-budget search: one formula family for several numbers]
    F3[F3 Dirac large numbers with a null]
    F4[F4 analogy engine on non-physics corpora: chemistry, biology, economics]
    F5[F5 astrophysical scaling atlas: dimensionless numbers of stars and planets]
    F6[F6 MDL of the corpus under a generated grammar]
    F7[F7 hadron spectrum: ratios and Regge slopes vs a random spectrum]
    F8[F8 symmetry-first search: which groups produce the observed integers]
  end
  PG --> F2
  PG --> F7
  A0 --> F1
  A0 --> F3
  A0 --> F4
  A0 --> F5
  A0 --> F6
  B0 --> F8

  subgraph C[C. Operator-level corpus - the big bet]
    C1[C1 pilot: 15 laws as operators: Maxwell, Poisson, Euler-Lagrange, Noether]
    C1 --> CG{C-gate: shared structure invisible at formula level?}
    CG -- yes --> C2[C2 grow to 60 operators + symmetry groups]
    CG -- no --> CN[CN close ZIP]
  end
  PG --> C1

  subgraph L[L. Literature and write-up]
    L1[L1 second prior-art pass: ATLAS side, D5-D9]
    L2[L2 write: instrument and negative-results note]
    L3[L3 rename: ATLAS clashes with CERN]
  end
  A0 --> L1
  L1 --> L2
  A0 --> L3

  F1 --> V
  F2 --> V
  D2 --> V
  BG --> V
  CG --> V
  V([V: new verdicts, decide the next pass])
```

## 2. Node cards

Each card: what, cost, what a win looks like, **kill rule**.

### A. Core hygiene

| Node | Do | Cost | Win | Kill |
|---|---|---|---|---|
| A0 | commit and tag the current state (needs your go) | minutes | a reproducible baseline | n/a |
| A1 | split the 166 equations into train / held-out by domain *and* by random; freeze it | hours | every later search can report held-out numbers | n/a |
| A2 | replace unsourced ledger values from the PDG (needs a source you can give me, or a pasted table) | hours | ledger fully sourced | n/a |
| A3 | audit a random 20% of the corpus against textbook statements, with the factor checked symbolically | hours | an error rate for the corpus | error rate above 5% means audit all |
| A4 | rerun meter and analogy on train only | minutes | numbers that are not self-confirming | n/a |

### P. Positive controls (new; this is the gap in the first pass)

The first pass only measured what the instrument does *not* find. Without
recall, "not found" is uninterpretable.

| Node | Do | Win | Kill |
|---|---|---|---|
| P1 | feed the meter the hydrogen line wavelengths; does it recover 1/n² structure | recovers the Balmer form | cannot, then the grammar is too narrow |
| P2 | feed baryon octet masses; does anything find Gell-Mann–Okubo | recovers it with p < 10⁻³ | cannot, then relations among *several* numbers need a different search (see F2) |
| P3 | plant a random short law in noisy data at varying noise; plot recall against noise and evidence budget | a recall curve | none; this is calibration |
| P4 | Titius–Bode as a known false pattern | flagged as chance after the next planets | flagged as real, then false alarm rate is too high |

**P-gate:** recall on planted and historical laws high, false alarms on the
known-bad pattern low. Fail means fix the instrument before anything else;
all verdicts so far are conditional on this.

### B. ATLAS (the core that has no verdict yet)

| Node | Do | Cost | Win | Kill |
|---|---|---|---|---|
| B0 | add integer targets (magic numbers 2, 8, 20, 28, 50, 82, 126; noble-gas closures) to the control set | hours | exact answers, hard to hit by luck | n/a |
| B1 | a shell-model composition operator: fill levels by a rule, no target read | days | reproduces the closures without being given them | cannot beat a lookup of the closure numbers (then it is not composition) |
| B2 | baselines: an EFT / RG-style description for the same targets | days | an honest bar | n/a |
| B3 | add bonding geometry so diamond ≠ graphite | days | separates a pair the additive baseline cannot | needs the answer as input |
| B4 | add order parameter so iron ferro ≠ para | days | separates state at fixed composition | same |
| B5 | transfer to a family not used in design | days | works on unseen objects | falls to the baseline, then write the negative |

**B-gate:** beats additive *and* B2 on held-out objects, with the leakage
guard on. If it fails, the result is "a signature of this kind does not
suffice", which is a result.

### D. Constants forensics

| Node | Do | Win | Kill |
|---|---|---|---|
| D1 | for every near-composition in the ledger, compute the residual and list candidate missing inputs | a ranked residual table | residuals all explained by known radiative effects |
| D2 | does a residual correlate with a parameter outside the composition | one case found blind (not told to look at the top mass) | none after the ledger is exhausted: close H2 |
| D3 | store every running value with scale and scheme | comparisons at a common scale | n/a |
| D4 | rerun Koide-type and unification tests at a common scale | tests that do not mix schemes | Koide fails at running masses: it becomes a pole-mass accident |
| D5 | collect published bounds on drift of α, μ, g_p (literature) | a table | n/a |
| D6 | what each unified model predicts for co-variation vs the bounds | a quantitative constraint on H3 | models already excluded: prune the proposed edges |

### F. FAFO lab (every probe boxed and logged)

| Node | Wild idea | Box | Possible find | Likely result |
|---|---|---|---|---|
| F1 | draw all 26 inputs from broad priors; how typical is the real set for features like hierarchy, near-degeneracy, closeness to stability | 1 day | the real set is atypical in a nameable way | typical, H0 stands |
| F2 | one formula family with a few shared constants explaining several numbers at once; budget is pooled bits | 1 week | a family whose pooled fit beats chance | none; but it is the right form of the question after P2 |
| F3 | Dirac large numbers (10³⁹, 10⁻¹²² and kin) tested against random ratios from the same pool | 2 days | one large-number relation surviving a null | numerology |
| F4 | run `seed.analogy` on chemistry, biology, economics corpora | 3 days | non-physics laws have the same few form classes, so form sharing is a property of any closed-form science, not physics | same classes (a useful null for H1) |
| F5 | dimensionless numbers of astrophysical objects (compactness, Mach, Eddington ratio...) tabulated over a catalogue; look for clustering | 3 days | clusters at simple values | smooth, log-uniform |
| F6 | minimum description length of the corpus under a generated grammar, comparing with node-count K | 3 days | a compression measure not fooled by renaming | agrees with K |
| F7 | hadron spectrum: mass ratios and Regge slopes vs random spectra | 3 days | structure beyond the known quark model | none beyond known |
| F8 | which symmetry groups produce the integer sets of B0 | 1 week | a unifying structure for the integers | group theory already explains them |

F4 and F6 are the creative bets with the best information per hour: F4
turns H1 from "none found" into a statement about what is special to physics.

### C. Operator-level corpus (the big bet, gated)

C1 is a pilot only: encode about 15 laws as operators (Maxwell as `dF = 0`,
`d⋆F = J`; Poisson; Euler–Lagrange; Noether pairs; wave and heat equations)
and ask whether `seed.analogy`-style abstraction finds shared structure that
the formula level hid. **C-gate:** yes means grow; no means close ZIP for
good. Cost is days for the pilot, weeks for growth, so it only starts after
the P-gate.

### L. Literature and write-up

| Node | Do |
|---|---|
| L1 | second prior-art pass on the ATLAS side (EFT, RG, multiscale ML potentials, cluster expansion) and D5–D9; full text of the five closest papers |
| L2 | a short write-up of instrument and negatives; negative results are the part nobody else has |
| L3 | rename (ATLAS clashes with the CERN experiment); package is `seed` for now |

## 3. Recommended path

1. **A0, A1, A3, P1–P4** (about a week). Without the P-gate every other
   result is conditional.
2. **B0, B1, B2** in parallel with **F4 and F6** (the cheap creative bets).
3. **D3 then D1** once A2 is done.
4. **PG, BG, CG, F1/F2, D2** feed **V**, then decide the next pass.

If you want pure core with no FAFO: A0 → P → B. If you want pure FAFO:
F4, F1, F3, F5 first, all of which only need the existing tools. My
recommendation is the portfolio above, because the P-gate is what stops FAFO
from producing confident-looking junk.

## 4. What I can run without you

Everything except: A0 (commit, your go), A2 (needs a PDG source), L3 (a name
is yours to choose), and any step that publishes. Everything else can run as
a chain: **P1 → P2 → P3 → P4 → A1 → A3 → B0 → B1 → F4**, each ending in an
updated `probes.md` row and a one-paragraph note, and stopping at any gate
that fails.

## 5. Risks, stated

- The P-gate may fail: the grammar is narrow (four leaves, no unary
  functions). That would *lower* confidence in the earlier negatives.
- ATLAS may be unfalsifiable as stated if the signature is allowed to grow;
  B1 forbids reading targets and B3/B4 forbid taking the answer as input.
- The corpus is mine and textbook-biased; A1/A3 only partly fix that.
- FAFO's main failure mode is volume: a lot of probes inflate the
  look-elsewhere correction. `probes.md` counts them so it shows.
