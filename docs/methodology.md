# Methodology

These are the rules the code enforces where it can, and the rules a human has
to enforce where it cannot. They come from section 10 of the original concept
note and are the reason this repository exists before any claim does.
For the seed search itself (what counts as found, the order of targets and
tests, the scoreboard of the leads) see [`seed-framework.md`](seed-framework.md).

## Definitions of success

| Level | Claim | Evidence required |
|---|---|---|
| I | Notation compression | Fewer written nodes, with the cost of every new definition charged to the result |
| II | Mathematical compression | Fewer independent variables, rules or operations at stated accuracy, compared against dimensional analysis / EFT / RG baselines |
| III | Physical unification | Laws derived from shared justified principles, plus at least one independent, falsifiable prediction |

`seed.metrics` measures **level I only** and reports it as such. Nothing in
this repository currently supports a level II or III claim.

## Hard rules

1. Do not assume a universal function or single parameter exists.
2. Do not fit formulas to constant values (numerology). A formula counts only
   with its chance-calibrated p from `seed.meter` and its evidence budget.
3. Algebraically equivalent formulas, inverses and definitions are not new
   laws. Enforced by `seed.canonical.shape_key` and
   `seed.mining.group_by_shape`; `tests/test_corpus.py` fails the build on
   unflagged duplicates.
4. Do not hide information in metafunction parameters, object identifiers, or
   large exception tables. A function that looks up an equation by domain id
   does not satisfy the goal. Implementation universality is not physical
   universality.
5. Prefer dimensionless quantities; keep units consistent. Enforced by
   `seed.dimcheck` on every corpus entry.
6. Distinguish physical scale, spatial dimension, state space and level of
   abstraction.
7. Do not reduce all interactions to electromagnetism without proof.
8. Do not assume magnetic mechanisms are identical across scales.
9. Do not force a scalar description where the system carries more information.
10. Always compare against dimensional analysis, EFT, RG, variational
    principles and the domain's own models.
11. Check symmetries, conservation laws and ranges of validity.
12. Test on equations and data that did not influence model selection.
    Account for uncertainties and for dependencies between data.
13. Report failures, counterexamples and cases where the representation gives
    no advantage. `seed.atlas.composition.evaluate` reports failures first.
14. Treat hypothetical quark substructure as architectural extensibility only,
    never as physical fact.
15. Separate empirical results from analytic results, demonstrations and
    hypotheses.
16. A claim that a result is real needs one step with outside information
    before it enters `findings/`: a null built before the run, data the
    project did not write, or a held-out source. Rereading the run's own
    output is necessary and not sufficient (`lessons.md`, iterations 109-111).
17. *Proposed 2026-12-15 from one imported run; owner decision pending.* A multi-start search needs a positive control: a mock target generated from the model's own random point must be recovered before a non-pass
    is reported as a closure. A non-pass without it is an upper bound on the minimum (imported run of 2026-12-15: the control failed for 2 of 4
    combinations and a rescan with more starts moved 3 of 15 into the pass set).
18. *Proposed 2026-12-15 from one imported run; owner decision pending.* A fit of a model family is evidence only if random targets drawn in a plausible range are not fitted by the same family and search
    (negative control). Report the rate of random targets fitted next to the fit. The random-target box is defined before the run: the data lie
    inside it, and it is at least 3 times wider than the data errors in every observable.
19. *Proposed 2026-12-15 from one imported run; owner decision pending.* After the numbers are frozen, a review by a reader who did not write the code (given the code and the results, not the conclusion)
    is run, and its answers are written next to the results in the same document. A result stated as a function of an input (top mass, alpha_s,
    null window) is reported as that function.

## Data hygiene

* Every corpus entry carries a **regime of validity** and a **source**.
  `Equation.check` rejects an entry missing either.
* Every entry carries a **kind**: `law`, `solution`, `definition`, `approx`,
  `identity`. Re-deriving a `definition` or `identity` proves nothing.
* An entry that is a rewrite of another is tagged `rewrite-of:<eid>`.
* Constants in `seed.symbols` are CODATA 2022 values (`data/codata-2022/`).
  Numeric values in `seed.atlas.control_set` and the unsourced entries of
  `seed.ledger` are **orientation values**, marked `sourced=False`. Replace them with sourced values,
  with uncertainties, before any numeric claim. SI-defined constants are
  `exact=True` — a statement about units, not about physics.
* `Registry.add` refuses a value without a source, and a value without either
  an uncertainty or `exact=True`.

## Leakage

The single largest risk for the ATLAS line is predicting a property that was
supplied as an input. `seed.atlas.signature.SignatureSpec.check_leakage`
refuses a schema where an input appears in a target's `determined_by`, or
where a name is both input and target. Target values live in
`PhysicalObject.targets` and composition operators are contractually
forbidden to read them.

## Explore and confirm

Two modes, kept apart. *Explore*: any data, any method; results are leads.
*Confirm*: only data that played no part in finding the lead. Only confirmed
results go into claims. Every search is recorded in `experiments/probes.md`
before it is trusted, with target, search space, null model, evidence budget,
kill condition and the number of tries; that count is the look-elsewhere
correction for everything else. Details: `research-strategy.md` §3.

## Metrics

Coverage, over a stated corpus:

    P = 100% * N_simplified / N_total

Cost reduction, both sides measured in the same representation language:

    K = 100% * (1 - L_after / L_before)

`L_after` **must** include the definitions of every structure introduced, plus
parameters, exceptions, selection rules and the equations left over.
`RewriteResult` reports `K` with the definition charged, and reports the
definition-free number explicitly labelled as the one not to quote.

For approximations, a compression figure is meaningless without an accuracy
criterion stated alongside it.

Secondary metrics to add as the project grows: prediction error, number of
independent parameters, computational cost, consistency with conservation
laws, cross-scale transfer, and stability against data uncertainty.

## What would falsify the programme

* Mined structures never exceed what Buckingham Π gives for the same symbol sets.
* Honest `K` stays near zero or negative once definitions are charged.
* No candidate signature beats `AdditiveComposition` on the discrimination
  pairs without being handed the answer.
* Every apparent cross-domain structure turns out to be a definition, a unit
  convention, or an artefact of how the corpus was written.

Each of these is a result worth writing down.
