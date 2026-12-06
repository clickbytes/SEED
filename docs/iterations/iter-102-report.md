# Iteration 102 report (2026-12-06)

Plan: [`iter-102.md`](iter-102.md). Probe 137. Result: **no source meeting the acceptance rule.**

- GitHub repository search (five phrasings, plus the API): one hit, `rustamath_physics`, a library, not a dataset.
- Hugging Face: the `srsd-feynman_*` sets are the Feynman equations already used (no unit file; the units are in the QDSR copy of iteration 98); `JoseEliel/lagrangian_generation` (GPL-3.0, 286,000 rows) is a machine-generated set of effective-field-theory Lagrangians from a software pipeline, written as token strings with random gauge charges (for example `U1 9/8`, `U1 1/7`). It is not a list of laws of physics, has no generalized coordinates or potentials in the form the finders read, and its contents come from a generator, not from people stating laws. Not used, not downloaded beyond the first 2,500 bytes for inspection.
- Other Hugging Face hits for "lagrangian" are flow-field and ocean-transport datasets (unrelated).

Status of the graph's external branch is unchanged: second unit-annotated source none; machine-readable Lagrangian list none.
