# Iteration 120 plan (2026-12-07): the second independent source, one more search by new paths

Graph node B of the owner's step graph, the single decision that governs F005 to F008 (rule 16 of `methodology.md`). Iterations 97 and 102 searched GitHub, the Hugging Face index and several web queries and found nothing. **Disclosure:** the Wikidata feasibility probes (`probe_wikidata*.py`) were run before this plan was written up; the acceptance rule below is copied unchanged from iteration 102.

## Acceptance rule (unchanged from iteration 102)

A source counts only if it lists laws of physics as formulas written by people other than this project (and not the Feynman set, directly or as a reworking), in a form the dimension tests or the Noether finder can read mechanically, without my selecting the items. Minimum for the dimension tests (F007, F008): at least 50 equations with a unit or dimension for at least 90% of their symbols. Minimum for the Lagrangian test: at least 20 Lagrangians with coordinates and velocities readable.

## Paths

Wikidata (the "defining formula" property P2534, its per-symbol qualifier P7235, and the unit properties) by the public query service; two further web searches (annotated equation datasets beyond Feynman; datasets of Lagrangians with Noether quantities).

## Reading rule

Source accepted only if the minimum is met; otherwise a negative row is added to `docs/negatives.md` and the owner's decision stays open. A source that fails the minimum but could serve a weaker test (formula-level F005 or F006 without units) is recorded as a possible follow-up, not used.

## Limits written now

Search paths are those I could think of and reach; a source behind a login or in a language or format I did not query is missed; a negative here does not say that no such source exists.
