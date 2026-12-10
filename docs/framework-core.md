# Framework core: how the work runs

Written 2026-12-07 at the owner's request: "we can have a separate framework, a core framework of the work ... the way we work needs to be systematised better". The repository grew one planning page per phase (plan, roadmap, next steps, plan tree, directions, strategy), and two kinds of rules were mixed in them: rules of method and rules of process. This page holds the process. It replaces nothing in the method, and every other framework hangs under it.

## 1. Layers

| layer | what it answers | page (canonical) |
|---|---|---|
| L0 question | is there a short rule from which the free numbers of physics follow? | [`concept.md`](concept.md) (history), [`seed-function.md`](seed-function.md) (the question as written) |
| L1 core (this page) | how one step of work runs, who decides, where every result is written | `framework-core.md` |
| L2 domain frameworks | what counts as evidence in one domain | [`methodology.md`](methodology.md) (hard rules, levels I to III); [`seed-framework.md`](seed-framework.md) (what counts as a seed, the bit rule, classes M1 to M7); [`uncertainty-sources.md`](uncertainty-sources.md) (ten kinds of uncertainty); [`classification.md`](classification.md) (conventions); [`compute.md`](compute.md) (the machine, the GPU engine, the rule for reduced precision) |
| L3 plan | what to do next, in order | [`plan-graph.md`](plan-graph.md), the only live plan; [`plan-tree-full.md`](plan-tree-full.md), the whole plan as one generated tree |
| L4 state | where the project stands | [`report.md`](report.md) (whole project), the latest full review ([`review-156.md`](review-156.md)), [`owner-checkpoint.md`](owner-checkpoint.md) (in plain words) |
| L5 records | what was done and found, append-only | `experiments/probes.md`, [`negatives.md`](negatives.md), [`leads.md`](leads.md), [`predictions.md`](predictions.md), `iterations/`, [`CHANGELOG.md`](CHANGELOG.md), `findings/` |

A new idea enters at L3 as a node of the plan graph and leaves through L5. A new domain (for example a framework for one candidate) gets its own L2 page and a line in this table.

## 2. One step of work (an iteration)

Use the [research map](research-map.md) for standing lead and variant bookkeeping. [AGENTS.md](../AGENTS.md) and [CLAUDE.md](../CLAUDE.md) point to the same workflow. The round checker enforces the map entry, probe, plan, report and reproduction record for mapped rounds.

| # | step | writes | required |
|---|---|---|---|
| 1 | the question, in one sentence, with the owner's words if the owner asked it | plan header | always |
| 2 | literature first: has someone done it? read level stated (section 4) | plan, "what was read" | always; if the answer is in print, close by citation (step 7) and stop |
| 3 | plan: data, rule, gates, kill condition, null built like the target, reading of every outcome, limits known before | `iterations/iter-N.md`, **committed before the run** | for every test; a description says "described, not gated" |
| 4 | instrument control: a planted or published case that the code must reproduce | gate G0 in the plan | for every computation |
| 5 | run | `experiments/<date>-iterN/` script and output | — |
| 6 | record | probe row (contiguous ids), report, `negatives.md` for every failed gate, `leads.md` for a lead, `predictions.md` for a prediction, CHANGELOG line | always, including null results |
| 7 | close by citation (instead of 3 to 5) | the citation and its read level in the plan or review | when the literature already answers |
| 8 | check | `scripts/audit_docs.py` clean; `pytest` passes (the project's `.venv`) | before every merge |
| 9 | merge | pull request, then merge | automatic (section 6) |
| 10 | update the plan graph and the memory note | `plan-graph.md` node status | after every merge |

## 3. Weight of a result

| kind | weight | example |
|---|---|---|
| sealed prediction that came true | strongest; cannot be tuned | E5 (Higgs mass, 2009), E9 (n_s, 1981) |
| registered test (plan, gates, null committed first) | counts, with its number of tries | iterations 134, 140, 142, 155 |
| closed by citation | counts as the cited work counts | SEED-03 (1991), Λ typicality (review 149) |
| post hoc re-read | reported, never decisive | iteration 145 |
| description, figure, review | suggests where to test; never evidence | iterations 148, 152, reviews |

A candidate is **finished on known numbers** once its bit budget by the rule of `seed-framework.md` is computed (iteration 155). After that, only sealed rows can move it.

## 4. Read levels (every outside number carries one)

memory (not looked up) < search summary < agent's reading of the HTML (short quotes, paraphrase) < own reading of the paper (section and equation numbers). A gate may rest on an agent's reading only with the equation or table number. Memory never decides a gate.

## 5. Records and numbering

- Iterations, probes, leads, envelope rows: the next free number is taken from the last record on `master`, after `git fetch`. Numbers taken by a parallel session are marked provisional until merged.
- Envelope rows are append-only: a row is never changed; outcomes are new lines under it.
- Reviews are named after the last iteration they follow (`review-128`, `review-149`, `review-154`, `review-156`).
- Every branch starts from a fresh `origin/master` (`git fetch` first). This was a source of a broken link and a failing test once (framework branch, review 149).

## 6. Who decides what

| decision | who |
|---|---|
| open a branch the owner holds (lead 42, the iteration 139 rerun of the F005 nulls) | owner |
| the form of SEED-10; names; visibility; anything sent outside the repository | owner |
| everything else under these rules: plans, runs, records, reviews | the working session |
| merge | the working session, without waiting, after the audit and the tests (owner's standing instruction, 2026-12-07) |
| stop | when only owner decisions remain, the session says so in one line and stops |

Side sessions (another model or another terminal) may run steps and push branches. Before writing a record, each session checks the running agents and the diff on `master`, so that two sessions do not take the same number.

## 7. When to stop a line

The stopping rule of [`report.md`](report.md) section 6 (no number of further tries pays back on numerology). A candidate stops on known numbers after its bit budget. A branch stops when its kill condition is met. A stop is recorded with its reason in the plan graph and in `negatives.md`.

## 8. Document map: canonical pages and history

| page | status |
|---|---|
| `framework-core.md`, `plan-graph.md`, `report.md`, `review-156.md`, `owner-checkpoint.md`, `seed-framework.md`, `compute.md`, `methodology.md`, `uncertainty-sources.md`, `predictions.md`, `leads.md`, `negatives.md` | canonical, kept current |
| `plan.md`, `plan-tree.md`, `roadmap.md`, `next-steps.md`, `directions.md`, `research-strategy.md`, `critical-review.md`, `synthesis.md`, `summary.md`, `verdicts.md`, `plan-lambda.md` | history: true when written, superseded by the canonical pages; kept so that the reasoning can be traced |
| `review-128.md`, `review-149.md`, `review-154.md`, `lambda-verdict.md`, `candidates-by-scale.md`, `analysis-120.md`, `timeline.md`, `lessons.md` | dated records |
