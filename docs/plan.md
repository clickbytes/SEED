# Execution plan (dependency graph)

> **Status (2026-12-07):** Record of pass one (iterations 1 to 14). Everything in it is done or superseded. Current state: [summary.md](summary.md).


Written so that work can proceed without a decision at each step. A node is
runnable when all its parents are done. Each node has a "done when" that can
be checked by command, not by judgement.

```mermaid
graph TD
  P0[P0 plan + probes.md] --> P2
  P0 --> P1
  P1[P1 literature pass: meter, determinacy, dependency graph] --> P7
  P2[P2 promote prototypes: determinacy, analogy, meter] --> P5
  P2 --> P6
  P3[P3 codata loader] --> P4
  P4[P4 ledger: 26 inputs + dependency graph] --> P7
  P5[P5 corpus 50 -> ~150] --> P6
  P6[P6 rerun determinacy + analogy on grown corpus] --> P7
  P7[P7 verdicts per hypothesis rung, docs updated]
  P3 --> P2b[P2b symbols read sourced values]
```

| Node | Work | Done when |
|---|---|---|
| P0 | this file; `experiments/probes.md` with the 2026-12-06 runs backfilled | both files exist, probes have a try count each |
| P1 | web search for prior art on: dimensionless-group discovery, numerology null tests, parameter dependency graphs, cross-domain law analogy | `docs/prior-art.md` with each claim tagged `found` / `not found` and a source, no claim without one |
| P2 | `seed.determinacy`, `seed.analogy`, `seed.meter` + CLI + tests | `pytest` green; `seed determinacy`, `seed analogy`, `seed meter` run |
| P3 | `seed.codata`: parse `data/codata-2022/allascii.txt` | test parses 355 rows, exact flags right |
| P4 | `seed.ledger`: SM inputs (26) as nodes, composed-from edges with precision, root count | `seed ledger` prints roots and counts; test enforces every derived node has parents |
| P5 | corpus extended to about 150, all dimension-checked, scoped, sourced | `seed validate` clean, no algebraic duplicates |
| P6 | determinacy and analogy rerun on the grown corpus; compare with the 50-equation numbers | experiment dir with output and notes |
| P7 | each rung of the hypothesis ladder gets a verdict (supported / refuted / open) with the evidence; roadmap and README updated | `docs/verdicts.md` exists, roadmap statuses current |

Stop rules are in `research-strategy.md` §7 and are applied at P7.

Out of scope for this pass: operator-level corpus (D11), flavour dataset (D6),
co-variation bounds (D9). They need literature that P1 only scopes.
