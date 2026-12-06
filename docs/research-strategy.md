# Research strategy

> **Status (2026-12-07):** Adopted before iteration 1 and executed once; the line of work actually followed is in [critical-review.md](critical-review.md) section 6 and [definitions.md](definitions.md). Current state: [summary.md](summary.md).


**Status:** adopted 2026-12-06 and executed once (`plan.md`, `verdicts.md`). It was a proposal when written. Supersedes the framing in
`concept.md` §8 ("main hypothesis") where they differ; `concept.md` is kept as
the historical statement.

## 1. The reframe

The concept note asks one binary question: *is there a seed?* If the answer is
no, the project has produced nothing. That is the wrong shape for research
that is partly exploratory.

The reframe: **the project builds an instrument and a map. The seed is one
possible reading of the map.** Every outcome then yields something:

| Deliverable | Useful even if no seed exists? |
|---|---|
| Numerology meter: chance-calibrated p and evidence budget for any claimed formula | yes: reusable, and nothing like it is in the repo's prior art yet (to verify, stage 2) |
| Parameter dependency graph: what is composed from what, to what precision | yes: its roots are the answer to "what is actually independent" |
| Determinacy + analogy tools: how much of a law is units, which laws share a form | yes: a corrected baseline for any compression claim |
| Atlas of negative results: what was tried, with null model and number of tries | yes: stops others and ourselves repeating dead ends |
| Control set + failing baselines for composition operators | yes: a benchmark |

## 2. A ladder of hypotheses instead of one

Each rung is weaker than the one above, is tested by the same instrument, and
gets its own verdict. Failing the top rung does not end the project; it moves
the verdict down.

| Rung | Claim | What would support it | What would refute it |
|---|---|---|---|
| H4 strong | One seed generates all parameters | A formula chain from one number to many, outside the evidence budget's noise | None found after calibrated search (already the expected result) |
| H3 few roots | Parameters reduce to a small number of roots, linked by relations | Dependency graph whose roots number far fewer than the 26 inputs, each edge verified | Graph stays flat: nearly every parameter is its own root |
| H2 structured residue | Where reductions fail they fail in a patterned way (like M_W vs top mass) | Residuals of near-compositions correlate with a missing input | Residuals are unstructured |
| H1 shared forms | Laws across domains share functional forms beyond what Gauss/Poisson/Noether already explain | Analogy classes that no known principle accounts for | Every class traces to a known principle |
| H0 null | Parameters are draws from a prior, filtered by observers | Candidate predictions never beat a broad prior | A candidate does beat it |

H0 is a result, not a failure: a calibrated "no structure beyond X" is
publishable and sharpens everything else.

## 3. "Fuck around until you find out", with a ledger

Exploration is allowed to be cheap and wild. What is not allowed is losing
count of how much was explored, because that is what turns a coincidence into
a false discovery.

**Probe protocol.** Before running anything, write a probe record:

1. target (the number or relation), and its measured precision;
2. search space (grammar, family, size limit), declared in advance;
3. null model (what random targets, what prior);
4. evidence budget in bits;
5. kill condition (what result means drop it).

After running: record the number of candidates tried, the best p, and the
verdict. Append to `experiments/probes.md`. The count of probes is the
look-elsewhere correction for everything else: a p of 0.01 after 100 probes
is not a finding.

**Two modes, kept apart.**

- *Explore*: any data, any method, results are leads only.
- *Confirm*: a lead is confirmed only on data that played no part in finding
  it: a parameter not used, a later measurement (e.g. the next tau mass), a
  held-out part of the corpus, or a prediction written down before the data.
  Only confirmations go into claims.

## 4. Questions to ask, in order

1. **Target.** Which numbers are independent inputs, and which are already
   derived? (ledger, D4). Until this is answered every search is aimed
   at unknown targets.
2. **Baseline.** How much of a law is fixed by units alone? (determinacy, D1).
   Ask this of every compression claim before accepting it.
3. **Chance.** Could random numbers have been matched as well, by a search of
   this size? (meter, D3). Ask this of every formula.
4. **Composition.** What does this parameter reduce to, with how many inputs
   and outputs? (D12). Difference zero means relabelling.
5. **Scale.** At which energy and in which scheme is the value stated? (D5).
6. **Co-variation.** If this were composed from that, how must they move
   together, and have they? (D9). This is the one test that needs no formula.
7. **Residual.** Where a near-composition fails, does the miss have structure?
   (H2). Treat misses as data.
8. **Null.** Does the candidate beat a broad prior? (D10).
9. **Exactness.** Can the object-level rules reproduce known integers: magic
   numbers, shell closures? (D8).
10. **Novelty.** Is it already done? (stage 2). Ask before building, not after.

## 5. What to change in the repo

| Where | Change | Why |
|---|---|---|
| `src/seed/` | promote `determinacy.py`, the analogy classifier and `numerology_meter.py` into `seed.determinacy`, `seed.analogy`, `seed.meter` with tests | they correct the baseline everything else leans on |
| `src/seed/ledger.py` (new) | parameters as nodes with status independent / derived / conventional, "composed from" edges, precision per edge, scale and scheme per value | targets (D4) and dependency graph (D12) |
| `seed.metrics` | add inputs-minus-outputs and the residue-based `K`; keep node-count `K` labelled as level I | current `K` rewards notation |
| `seed.symbols` | migrate placeholder values to sourced ones read from `data/`; store scale and scheme with every running quantity | stage 3, and prerequisite for D5 |
| `docs/methodology.md` | add the explore/confirm split and the probe protocol; rule 2 becomes "a formula counts only with its chance p" | turns a prohibition into a measurement |
| `docs/concept.md` | leave as is; add a pointer to this file and the ladder | history stays readable |
| `docs/roadmap.md` | resequence: ledger and meter before any metafunction search (stage 5) | gate for stage 5 |
| `experiments/probes.md` (new) | probe log with try counts | look-elsewhere accounting |
| `experiments/` | every run states its rung and whether it is explore or confirm | keeps leads from becoming claims |
| ATLAS control set | add integer targets (magic numbers, shell closures) beside the discrimination pairs | exact answers are hard to pass by accident |

Not now: the operator-level corpus (D11). Decide it after the baseline
corrections report how little is left at formula level.

## 6. What to loosen, what to keep

Loosen:

- "Seed" may be a *set of roots*, a *fixed point of a scale transformation*, a
  *symmetry*, or *nothing* (H0). All are answers.
- Success is not "all 26 parameters reduced". One verified relation outside
  known theory counts; so does a verified negative.
- Methods may be borrowed from anywhere (symbolic regression, graph mining,
  lattice searches), as long as they pass through the probe protocol.

Keep, because these are what make a result trustworthy:

- chance calibration and evidence budget on every formula;
- inputs minus outputs on every composition;
- confirmation only on data that took no part in the search;
- failures logged with the same care as hits.

## 7. Stop and pivot rules

- If the dependency graph, built carefully, has close to as many roots as
  inputs, drop H4 and H3 and keep the instrument.
- If the corpus residue (after determinacy) is only rational numbers and π
  at 150 equations, ZIP at formula level is finished; go to D11 or stop it.
- If no analogy class survives "known principle accounts for it", drop H1.
- Re-open any of these only on new data or a new method, not on a new
  formula for the same numbers.

## 8. Next five steps

1. Stage 2 literature pass (prior-art.md): meter, determinacy, dependency
   graph. Is any of it already done, and by whom?
2. Promote determinacy, analogy and meter into the package with tests.
3. Build the ledger from CODATA plus a short sourced list of the 26 inputs.
4. Start `probes.md`; backfill the runs of 2026-12-06 as the first entries.
5. Grow the corpus to ~150 and rerun determinacy and analogy: this is the
   first test of whether ZIP has anything to compress.
