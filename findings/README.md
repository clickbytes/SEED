# Findings

A result enters this folder only if it meets **all** of:

1. It is stated with its scope (which data, which corpus, which instrument).
2. It survived at least one control that could have removed it: a frozen held-out set, a pre-registered gate, a shuffled or random null, or replication on independently sourced data.
3. Its caveats are written next to it, including whether the result is new or a measurement of something already known.

Everything else stays in `docs/iterations/` and `experiments/probes.md`. A finding can be withdrawn; withdrawals stay in the file with the reason.

| id | finding | type | new? |
|---|---|---|---|
| [F001](F001-units-fix-most-physics-laws.md) (**withdrawn**, iteration 46) | Units alone fix 61% of physics laws up to one number, against 19% in chemistry, biology and economics; the gap comes from fewer independent dimensions per quantity outside physics | positive, measured; **narrowed in iteration 44: equals a vocabulary null (60.2%), so it is a property of the quantities, not of the laws** | known in kind (dimensional analysis); the numbers are ours |
| [F002](F002-the-left-over-numbers-are-geometry.md) | Once units fix a law, the remaining number is 1, a small fraction or a pi from geometry in about 90% of cases (95% counting every pi) | positive, measured | known in kind; the census is ours |
| [F003](F003-no-short-formula-for-codata-ratios.md) | No formula of up to 4 leaves over {1..9, pi, e} matches any precise CODATA mass ratio within 3 sigma, with recall measured | negative, with power | new as a calibrated negative |
| [F005](F005-laws-are-compressible-by-shared-pieces.md) | An independent corpus of 100 laws is compressible by a dictionary of 11 shared pieces (826 bits, 9.3%; null 4 bits); the saving survives removal of duplicate templates (355 bits on 74 formulas); second source (iteration 122): 322 of 803 nodes transfer, 292 of them one ratio shape | positive, controlled | known in kind (the pieces are textbook principles); the measurement is new |
| [F006](F006-limit-relations-between-laws.md) | Exact limit relations between laws exist among independent formulas (4 links, 3 relations, null 0 in 15 runs) and are sparse; the finder recovers 20 of 21 planted pairs | positive on one corpus; **not replicated** on QUDT (iteration 122: 0 links, gate power 0.96) | known in kind (limits between theories); the measurement is new; iteration 133: replicated weakly on the Wikipedia list of Constantin et al. (2 links, a law and its generalisation) |
| [F007](F007-simple-structural-symmetries.md) | Exchange symmetry (21 vs about 9) and power-law scaling (92 vs 85 formulas; exponents 95% in {1, -1, 2, -2}) of formulas, above a strong shuffled baseline; with the authors' units (iteration 99): exchange 23 vs 9.9, scaling beyond units 39 vs 30.5 | positive, weak; second source (iteration 122) undecided: three tests under their power threshold | known to physicists; the measurement of their share is new |
| [F008](F008-pi-is-geometry-cycle-or-normalisation.md) | pi in formulas is sphere/circle, cycle or Gaussian normalisation: rules written first explain 51% of 69 nodes; coefficient tied to its companion (p < 0.0001); h = 2 pi hbar removes every pi from 11 of 14; with the authors' units (iteration 99): 56% of 41 nodes, p = 0.0019 | positive, controlled; known physics | known (Gauss's law, angular frequency); the count is new |
| [F004](F004-shared-forms-are-domain-specific.md) | The functional forms of physics laws are more domain-specific than chance; the cross-domain count carries no information | negative | new for this corpus |
| [F009](F009-modular-flavour-grammars-fit-anything.md) | Minimal A4/S4 modular lepton grammars with P = 3 or 4 fit NuFIT 6.0 and also fit 7 of 10 and 10 of 10 random targets; with the modulus alone they fail (chi2 274) | negative, with a null | new as a calibrated negative; imported, not reproduced here |
| [F010](F010-quark-tau-link-fails.md) | One modulus shared by the quark rows (single-coupling rows) cannot reproduce the quark masses and CKM: 0 of 599 pairs, best chi2 5224 | negative | new for this grammar; imported, not reproduced here |

## Note (iteration 46)

F001 was withdrawn after the independent-corpus test: 26% unit-fixed (null 40%), not 61%. F002 was recounted on the independent corpus in iteration 50 and is uninformative (see its status line). The strongest positive result is F005, measured on the independent corpus, narrowed in iteration 53 (no name-level transfer to the 20 bonus formulas) and partly restored in iteration 55 (shape-level pieces transfer to the own corpus, including its frozen held-out half).

## Leads, ranked (2026-12-06)

> Superseded in part by iteration 44: lead 1 was narrowed by a vocabulary null. The current plan is the single line of work in [`../docs/critical-review.md`](../docs/critical-review.md), section 6.

Not findings. Ordered by how much a next experiment could strengthen them.

0. **F005 (current strongest).** Next test: a second independent corpus, and a name-invariant dictionary (the Lorentz factor with `v` and with `u` as one piece). Superseded text of the former lead 1 follows.
1. **F001 + F002 together (withdrawn / uninformative, see above): "a physics law is mostly units plus geometry".** The strongest result in the repository and the one with a clear test left: the corpus was written by the same author who analyses it, so selection is the main threat. Next: rebuild the count on an equation list assembled by someone else (a textbook index or a public formula collection), frozen before analysis, and check the 61% / 19% gap and the 90% share there. If it holds, it answers the project's question in a plain form: the structure physics laws share is dimensional homogeneity plus the geometry of three-dimensional space; no further seed is needed to explain the corpus.
2. **H2, structured failures.** The most original idea in the plan and untested beyond one textbook case (electroweak M_W). A residual engine that looks for compositions whose miss correlates with a missing input could find something not already known. High risk, no result yet.
3. **Koide relation for charged leptons.** The only numerical relation that survives the meter (-0.92 sigma; chance 0.2-0.6% within its family). Known since 1981 and heavily studied; the quark versions fail with the data used here. Better data cannot come from this project; low chance of a new result.
4. **Moseley with a relativistic term.** Recovers known physics (fixed exponent 2 plus a correction extrapolates 3-20 times better than a free power law); a check of the instrument, not a lead toward new structure.

## Note (iteration 122)

The replication of F005 to F007 on the QUDT definitions (one run, plan and power table committed before it): F005 passes its gated test, almost entirely through the ratio shape; F006 fails its gated test (0 links, power 0.96) and is now a description of one corpus; F007 cannot be decided (three tests under the power threshold, same direction). F008 has no second source. Report: [`../docs/iterations/iter-122-report.md`](../docs/iterations/iter-122-report.md).

## Note (iteration 121)

A second independent source is feasible: the QUDT quantity-kind definitions (371 equations, 144 fully dimensioned). The replication of F005 to F007 on it has not been run. The earlier external test on Wikipedia had power 0.20 and 0.025 (see F006, F007). F008 has no replication source. Details: [`../docs/analysis-120.md`](../docs/analysis-120.md), [`../docs/iterations/iter-121-report.md`](../docs/iterations/iter-121-report.md).
