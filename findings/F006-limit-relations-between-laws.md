# F006: exact limit relations between laws exist in an independent corpus, and are sparse

**Status:** finding for one corpus (2026-12-06); **not replicated** on a second source (iteration 122); **replicated weakly** on a third source assembled by others (iteration 133: 2 links, both a law and its generalisation). Sources: probes 103-106 and 155; iterations 58-61 and 122.

## Statement

Among the 120 formulas of the Feynman and bonus sets (not written by this project, nothing planted), taking the limit of one variable to zero or infinity gives exactly another formula of the set in 4 cases (3 distinct relations): a Gaussian centred at theta1 to the centred Gaussian (theta1 -> 0); the potential of a moving charge to the Coulomb potential (c -> oo, and also v -> 0); the waveguide wavenumber to the free-space wavenumber (d -> oo). The same procedure on 15 relabelled copies of the corpus gives 0 links every time.

## Instrument and its power

The finder (sympy limits plus exact lookup) recovers 20 of 21 planted limit relations in a hand-written family corpus (`src/seed/corpus/families.py`, iteration 60), including the Newton limits of special relativity, Planck to Rayleigh-Jeans, and Kepler for a test mass. A shape-level version (iterations 58-59) had no power; exact matching has.

## Caveats

- Three relations among 120 formulas: the set holds one form of each law, so most parent-child pairs are absent by construction. At most 2.5% of the formulas could be saved by writing them as limits of another.
- The recall measurement uses a family corpus written by this project with the answer in view; the 95% is a check of the instrument.
- Exact matching depends on variable naming within a corpus: pairs with different names for the same quantity (`m` and `m_0`) are not found.
- Whether the three relations are special to this corpus or typical of physics is not measured.

## External check (iterations 91 and 94)

66 equations parsed mechanically from eight Wikipedia equation lists: 5 links against a relabelling-null maximum of 5 (gate not met; two true relations behind them: damped to undamped oscillator, canonical momentum to `m v`). F006 is **not confirmed** on external data; the set is small and the parse favours short scalar equations. (An earlier version of this check reported the gate met because of a parser bug; retracted, see `docs/iterations/iter-91-report.md`.)

## Power of the external test (added after iteration 120)

At the rate of the first source (4 links in 120 formulas) the Wikipedia set of 66 equations was expected to give 2.2 links, and the gate "above the null maximum of 5" had power 0.025. The run could not have confirmed the finding; it is open in both directions. A source needs 48 to 237 formulas, depending on the null it produces (`experiments/2026-12-07-analysis120/power.py`).

## Second independent source (iteration 122): not replicated

On the 153 parsed QUDT definitions the finder found **0 exact limit links**; the 15 relabelled copies gave at most 1 (the gate "above the null maximum" was applied because the null maximum was 2 or less). The first source's rate (4 links in 120 formulas) predicts 5.1 links in 153; the gate had power 0.96 and the probability of 0 links at that rate is 0.006. The result is a failed gated replication. A possible cause, not tested: a definition of a quantity is rarely the limit of another definition, so the population has almost no parent and child pairs. F006 stands as a description of one corpus of laws and is not a statement about laws in general. Report: [`iter-122-report.md`](../docs/iterations/iter-122-report.md).

## What would withdraw it

A second independent corpus giving no more links than its relabelled null. **Met in iteration 122 for the QUDT definitions** (see above); the finding is kept as a description of the Feynman and bonus formulas only.

## Statistics (iteration 130)

First source, 1,000 relabelled copies instead of 15: 976 give no link, none gives 4 or more; p = 0.0010. Passes a Bonferroni correction over the 21 gated tests, not one over all 169 probes. The finding stays "not replicated" on the second source.

## Third source (iteration 133)

On 105 formulas of Constantin et al. (Wikipedia list and inflaton potentials; power 0.86, gated): 2 exact limit links against a null maximum of 1 in 300 relabellings, p = 0.0033. Both are a law and its generalisation that stand next to each other in the Wikipedia list (modified Arrhenius with n -> 0, Bernoulli head with v -> 0), so they show that the finder works on another source and that such pairs are not produced by chance, not that theories are linked. The count had been seen once before the freeze (disclosed in the plan).
