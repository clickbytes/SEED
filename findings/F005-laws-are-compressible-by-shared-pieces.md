# F005: the laws of an independent corpus are compressible by a small dictionary of shared pieces (within source)

> **Narrowed (iteration 53):** a dictionary learned on these 100 formulas saves nothing on the 20 bonus formulas from other books (0 of 488 nodes; null 0). The result holds within the Feynman-Lectures set only.

**Status:** finding (2026-12-06). Sources: probes 093-095; iterations 47-49; corpus: the 100 Feynman equations (`data/feynman/`), not written by this project.

## Statement

Written as expression trees, the 100 formulas repeat sub-expressions far beyond what their tree shapes and the popularity of their quantities give (compression of non-leaf nodes: 0.263 against a null mean of 0.115, constants-only pieces excluded). A greedy dictionary of 11 pieces of at least 4 nodes shortens the corpus by 826 bits (9.3% of 8,841 bits); relabelled corpora give 4 bits (95% interval 1-18). After removing formulas that repeat an earlier template and formulas that contain nothing of their own, 74 formulas still compress by 355 bits (5.2%) against 8 (6-16) for the null.

## The pieces

The Lorentz factor, the Planck / Bose-Einstein occupation factor, a magnetic Boltzmann argument, the Doppler factor `1/(1 - v/c)`, a depolarisation factor, the squared Euclidean distance. Each has a textbook origin; none is unexplained.

## Controls it survived

Two relabelling nulls (uniform; popularity-preserving), a stricter dictionary rule that excludes bare reciprocals, and de-duplication by template and subsumption. The second null and the dictionary rule were added after seeing the first results, which is stated in the reports.

## Caveats

- One corpus of 100 formulas, textbook-level classical and some quantum physics, chosen by its authors for symbolic regression; no cosmology or particle physics.
- The measure is on sympy's canonical form of each formula and a flat token cost; the dictionary matches variable names, so the Lorentz factor written with `v` and with `u` counts as two pieces.
- Repeated pieces reflect derivation relationships among laws as well as common mechanisms; the de-duplication is a proxy, not a derivation graph.
- This says that laws are made of reusable pieces. It does not say the pieces are anything other than the known principles of physics.

- Second corpus (iteration 52, the repository's own 166 short equations, not independent): the saving is 4.1% against 9.3%, essentially one piece (the Lorentz factor), above its null in the whole corpus and the train half, and unmeasurable in the 53-formula held-out half. So the result is not yet replicated on held-out data.

- Shape-level view (iteration 54): with every variable replaced by one placeholder the 100 formulas compress by 20.8% of their nodes (null 107 of 1,257 nodes against 261). The pieces that transfer to the 20 bonus formulas (24 nodes against a null of 1.8) are generic algebraic idioms (a difference, a ratio, a difference of squares); the null shuffles operators and so also breaks such idioms, so this transfer does not show shared physics.

- Cross-source (iteration 55): the 19 shape-level pieces learned on the 100 formulas, applied unchanged to the repository's own 166 equations, save 190 nodes (null 69 [52, 94]); in the frozen held-out half 49 nodes (null 28 [17, 38]). Pieces that occur include the quadratic-energy shape `1/2 S S^2` (8 formulas) and, in the whole corpus, the Lorentz-factor shape (5). Both corpora are textbook physics, so this is transfer within textbook sources.

- Leave-family-out (iteration 64): removing the 6 formulas with the Lorentz factor costs 44% of the bits (826 to 460); after removing the formulas of the six largest pieces (17 formulas) the remaining 83 still save 74 bits against a null of at most 17. The sharing is concentrated (relativity, thermal radiation) with a long tail.

## Second independent source (iteration 122)

On the QUDT definitions of quantities (153 parsed equations, 803 nodes) the 19 shape-level pieces learned on the 100 Feynman formulas save 322 nodes against a null of 87.4 [60, 119]. The test was gated with power 1.00: **pass**. But 292 of the 322 nodes come from one piece, the quotient of two quantities, which is in 48% of the QUDT formulas and in 5% of the Feynman formulas; without it the transfer is 30 nodes against 20.2 [11, 29] (post hoc, above the 97.5th percentile by one node). So the result holds in a second source in the sense that a ratio is a shared piece; the specific physical pieces (Lorentz, Planck, Doppler factors) do not occur in definitions of quantities. The population is definitions, not laws. Report: [`iter-122-report.md`](../docs/iterations/iter-122-report.md).

## What would withdraw it

The compression falling inside the relabelling null on a second independent corpus (for example a list of equations from a different textbook series).

## Statistics (iteration 130)

Every null behind this finding used 100 to 200 draws, so each p-value is bounded below by 0.005 to 0.025 and none can be shown to pass a correction for the number of probes (0.0003 over the log, 0.0024 over the 21 gated tests). The effect sizes are large; a rerun with at least 5,000 draws is open ([`../docs/iterations/iter-130-report.md`](../docs/iterations/iter-130-report.md)).

## Third source (iteration 133)

On the corpora of Constantin et al. the transfer test had power 0.75 and was not gated. Described: 256 of 2,124 nodes saved by the Feynman dictionary, above all 1,000 shuffles, but 78% of it is one entry, the quotient of two symbols (the potentials are functions of x/c). As on QUDT, what transfers is mainly the ratio shape.
