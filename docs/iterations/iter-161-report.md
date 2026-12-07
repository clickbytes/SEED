# Iteration 161 report (2026-12-07): the neutrino rows against NuFIT 6.0

Check: [`iter-161.md`](iter-161.md). A comparison with a published global fit (NuFIT 6.0, arXiv 2410.05380, table 1); there is no script. Probe 200.

**Question.** Where do the three neutrino rows (E6, E7, E8) stand on the CP phase δ and the octant of θ23?

**Answer.** No row is killed, and none is confirmed. The fit gives two answers, with and without the Super-Kamiokande atmospheric data, and the two differ more than the rows do.

**E6** (inverted ordering):
- δ = 275° sits on the inverted-ordering best fit (274° and 285°).
- θ23 is high by 1.3 to 2.3σ.
- Its ordering is disfavoured by Δχ² 6.1 once the atmospheric data are added.

**E7** (normal ordering) fits the analysis with the atmospheric data:
- θ23 in the first octant, −0.85σ;
- δ 259° at +1.8σ.

Without those data it lies outside 1σ in δ, but inside the 3σ range.

**E8** has lost ground:
- Its window δ in [5°, 40°] lies outside the 3σ range of the fit with the atmospheric data.
- Its window [320°, 355°] is outside 1σ in both analyses.

The best case of iteration 155 (+2.99 bits for δ inside a window of E8) now needs δ in that second window.

**What changes.**
- Outcome lines go under E6, E7 and E8.
- Lead 46 is annotated.
- Node S3 is closed.
- The decisive data are still JUNO, DUNE and Hyper-K (W4).
