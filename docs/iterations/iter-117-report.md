# Iteration 117 report (2026-12-07): H-conic, pi in compact and non-compact formulas

Plan: [`iter-117.md`](iter-117.md) (definitions, gate and expectation written before the classification was run). Script and output: `experiments/2026-12-07-iter117/hconic117.py`, `output-iter117.txt`. Probe 150. Data: 120 formulas of the authors' sets with their unit labels.

## Results

| measure | result | registered | verdict |
|---|---|---|---|
| BOOST formulas (c with another velocity variable) | 13 of 120: the Lorentz transformations (I.15.3x, I.15.3t), relativistic mass, momentum and energy (I.10.7, I.15.1, I.48.2), velocity addition (I.16.6), Doppler (I.34.1, I.34.14), relativistic charge density and current (II.13.23, II.13.34), the moving-charge potential (II.21.32) and two bonus formulas (test_10, test_15) | list printed and checked: all are boost-type | classification checked |
| 1. pi in BOOST against the rest | **1 of 13 (8%) against 38 of 107 (36%)**; one-sided Fisher p = 0.036 | expectation: BOOST lower; gate p < 0.05 | **met**, marginally |
| 2. BOOST against CONTROL-c | 8% against 9 of 16 (56%) (c in electromagnetism and quantum formulas); p = 0.008 | isolate the hyperbolic structure from c | holds |
| 3. TRIG (27 formulas, exploratory) | pi in 6 (22%) against 33 of 93 (35%); two-sided p = 0.25 | no gate | no difference |
| 4. post hoc, domain-matched | inside volume I (mechanics-type) 0 of 8 BOOST against 10 of 43 (23%) non-BOOST; p = 0.15 | not registered | **not significant**; 8 formulas cannot reject (a random group of 8 has no pi with probability 0.12) |

The one BOOST formula with pi is II.21.32, q / (4 pi epsilon r (1 - v/c)): the Coulomb potential of a moving charge. Its pi is the sphere of the Coulomb part, and the hyperbolic factor (1 - v/c) carries none. **Among the 12 other boost-type formulas none has pi.**

## Reading

- **The registered gate is met and the hypothesis is consistent with the data, but not confirmed.** Boost-type formulas have a lower share of pi than other formulas (8% against 36%) and than other formulas with c (8% against 56%). The domain-matched check shows that part of the difference is that mechanics-type formulas have a lower base rate of pi (23%) than the sets as a whole; inside that matched group the difference is not significant (p = 0.15, n = 8).
- **What the single exception shows is the point of the hypothesis.** The pi in II.21.32 belongs to the spherical Coulomb field, the compact part; the Lorentz factor adds none. In the data, pi sits with the sphere, the cycle and the Gaussian (F008) and not with the boost.
- **Trigonometric functions do not carry pi as text** (22% against 35%, no difference): periodic structure is written without pi inside the function, so the compact side of the hypothesis cannot be tested by this proxy. The hypothesis is therefore tested on its non-compact side only.
- **Status for the synthesis:** H-conic goes from "hypothesis, untested" to "supported on the non-compact side by a marginal gate, not separated from a domain base-rate effect, compact side untestable by this proxy, one source". By rule 16 of `methodology.md` it is not a finding until a second independent source or a Lagrangian-based classification (symmetry group read from the Lagrangian rather than inferred from units) confirms it.

## Limits

A unit-based proxy for a group-theoretic property; 13 formulas, one gate, one of which marginal; one author's set plus 20 bonus formulas; the domain-matched check is post hoc and underpowered; the compact side is not tested.
