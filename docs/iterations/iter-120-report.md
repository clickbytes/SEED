# Iteration 120 report (2026-12-07): one more search for a second independent source (negative)

Plan: [`iter-120.md`](iter-120.md). Probes and outputs: `experiments/2026-12-07-iter120/` (`probe_wikidata.py`, `probe_wikidata2.py`, `probe_wikidata3.py`, `probe_item.py`; their printed output is quoted below because the scripts query a live service). Probe 153.

## What was found

| path | result | against the acceptance rule |
|---|---|---|
| Wikidata, items with a defining formula (P2534) | 112,766 items, almost all mathematical (sequences, numbers, polygons) | not physics |
| Wikidata, statements with the per-symbol qualifier (P7235) | **13** in total (examples: a Ford circle, a centred nonagonal number) | far below 50 equations with annotated symbols |
| Wikidata, physical quantities (Q107715 and subclasses) with a defining formula | **126** | a set of formulas, but of constants and definitions (speed of light, fine-structure constant, Planck time, Stefan-Boltzmann constant) |
| ... of which with a unit of measurement (P2237 or P8111) | **33** | the unit of the defined quantity only, not of every symbol |
| web search, annotated equation datasets beyond Feynman | the closest is SRSD (Matsubara et al., arXiv:2206.10540), a re-sampling of the same Feynman equations with physical ranges; no new source | **not independent** of the Feynman set |
| web search, datasets of Lagrangians with Noether quantities | none; methods and tools only (arXiv:2302.04400 infers Lagrangians from data; a package for symbolic field theory, arXiv:2611.17359, could generate examples) | none to read |

**Result: no source meets the acceptance rule.** The owner's decision (a second independent source with units or Lagrangians) stays open.

## Possible follow-ups, not done

- **Wikidata as a formula-level source:** 126 physical-quantity formulas in LaTeX could serve F005 and F006 without units (as iteration 91 used 66 Wikipedia equations), after a LaTeX-to-expression parser; the set is small, dominated by constants and definitions, and the earlier Wikipedia run did not confirm F006 and F007. Expected value low.
- **Generating Lagrangians with a symbolic package** would not be an independent source (I would be the author of the choice), so it is not a substitute.
- **Authors of benchmarks** (Feynman set, SRSD) could be asked for annotated sets of other textbooks; this is a request to people, not something this repository can do.

## Reading

The bottleneck stated in the owner checkpoint is real and has now been searched through four routes (GitHub, the Hugging Face index, the web, Wikidata) in three iterations. F005 to F008 therefore stay "within one source" and graph node C (H-conic compact side, F005 to F008 outside one source) stays blocked on the same decision.

## Limits

A negative of reachable paths; the Wikidata coverage of physics formulas may grow; I did not parse the 126 LaTeX strings.
