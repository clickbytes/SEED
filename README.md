# seed

Searching for shared mathematical structure across physical laws.

**Status: research scaffolding. No physical claim is made or supported here.**

Three lines of work, after the stages in [`docs/concept.md`](docs/concept.md):

- **SEED** — do physical constants and parameters share an origin?
- **ZIP** — can many laws be compressed onto a shared structure?
- **ATLAS** — is there one scalable representation of a physical object?

What this repository currently contains is a measuring instrument and a set of
baselines, built so that a candidate structure can be tested and, more
importantly, falsified. Everything it reports today is level-I (notation)
compression of a 166-equation corpus, which is not a discovery and is labelled
as such everywhere it appears.

## Install

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -e ".[dev]"
```

## Use

```powershell
.venv\Scripts\python.exe -m seed.cli validate          # load and check the corpus
.venv\Scripts\python.exe -m seed.cli pi G M r c         # dimensionless groups
.venv\Scripts\python.exe -m seed.cli mine --top 15      # recurring expression shapes
.venv\Scripts\python.exe -m seed.cli rewrite "G*M/(r*c**2)" --name Xi_g
.venv\Scripts\python.exe -m seed.cli atlas              # composition baseline
.venv\Scripts\python.exe -m seed.cli determinacy --list   # how much of each law is units
.venv\Scripts\python.exe -m seed.cli analogy --members --shuffle 100   # shared forms, with the shuffled-domain control
.venv\Scripts\python.exe -m seed.cli meter                # chance-calibrated formula search
.venv\Scripts\python.exe -m seed.cli ledger --nodes       # independent inputs, dependency graph
.venv\Scripts\python.exe -m seed.cli report             # validate, mine, rewrite, atlas in one pass
```

## Layout

```
src/seed/
  dimensions.py     SI dimension vectors with exact rational exponents
  symbols.py        symbol registry: dimension, value, uncertainty, source
  dimcheck.py       dimensional consistency of sympy expressions
  equations.py      corpus entries: expression + kind + regime + source
  corpus/           domain modules; load() validates every entry
  canonical.py      canonical forms; shapes modulo coefficient, power, inversion
  buckingham.py     Buckingham-Pi groups (the baseline to beat)
  mining.py         recurring shapes across the corpus (same symbols)
  determinacy.py    how much of each law is fixed by its units
  analogy.py        shared functional forms across domains
  meter.py          numerology meter: chance-calibrated formula search
  fit.py            one-variable law search with chance nulls (Balmer-style data)
  split.py          frozen train / held-out split of the corpus
  ledger.py         independent parameters and dependency graph
  codata.py         reader for the CODATA listing in data/
  metrics.py        coverage P and cost reduction K, definitions charged
  atlas/            object signatures, composition operators, control set
  cli.py            command line
docs/
  concept.md        the concept note, with its own corrections
  methodology.md    rules, data hygiene, metrics, what would falsify this
  roadmap.md        12 stages with honest status
  research-strategy.md  how to steer: hypothesis ladder, probe protocol, repo changes
  directions.md     directions the concept note missed, ranked, with first measurements
  plan.md           execution graph for pass one (done)
  next-steps.md     graph of possibilities for pass two, with gates and kill rules
  iterations/       one plan and one report per iteration (pre-registered gates)
  negatives.md      every failed or withdrawn result in one table
  summary.md        one-page current state
  CHANGELOG.md      what each release contains
  owner-checkpoint.md  decisions waiting for the owner
  prior-art.md      first literature pass (abstracts only)
  verdicts.md       what the evidence supports, per hypothesis rung
data/               external data, kept exactly as retrieved (CODATA 2022)
experiments/        dated runs and probes.md, the log of every search for structure
tests/
```

## Ground rules

Read [`docs/methodology.md`](docs/methodology.md) before adding anything. The
three that bite most often:

- an algebraically equivalent formula, an inverse, or a definition is **not** a
  new law — `seed.canonical` and the test suite enforce this;
- `L_after` always includes the cost of every definition introduced, so
  renaming cannot look like compression;
- if the goal is to predict a property, that property must not be an input —
  `seed.atlas.signature` refuses schemas that leak.

Registry constants are CODATA 2022 (`data/`). Quark masses, mixing parameters
and the ATLAS control set are orientation values, marked unsourced; replace
them from the PDG before quoting any number.

## Tests

```powershell
.venv\Scripts\python.exe -m pytest -q
```

## Findings

Results that survived a control are in [`findings/`](findings/README.md), with a ranked list of leads.

The measures and rules the project works by are on one page: [`docs/definitions.md`](docs/definitions.md); the critical review of the whole approach is [`docs/critical-review.md`](docs/critical-review.md).
