# Verdicts on the hypothesis ladder

> **Status (2026-12-07):** Verdicts as of the end of pass one. Later results changed several rungs; the current reading is in [summary.md](summary.md) and [findings/](../findings/README.md).


**As of 2026-12-06**, after the first full pass of `plan.md`. A verdict is
about the evidence in this repository, nothing more. "Not supported" means
the instrument looked and found nothing; it does not mean nothing exists.

| Rung | Claim | Verdict | Evidence | What would change it |
|---|---|---|---|---|
| H4 | One seed generates all parameters | **not supported** | Probes 001, 002: no formula beats chance at the evidence budget (1/α: corrected p = 0.55; m_p/m_e: 6π⁵ at 3 leaves p = 0.009, corrected p = 0.025, off by 10⁶ σ today). Probe 004: no ladder, no geometric sequence, no integer lattice in the nine fermion masses. | A formula with p < 10⁻³ inside the evidence budget that survives the next digit. |
| H3 | A few roots, linked by verified relations | **open, small** | Ledger: 26 independent Standard Model inputs; 12 of 27 derived nodes carry checkable relations, 9 are relabellings, 6 definitions. Three hypotheses (Koide, Cabibbo, unification) would cut 26 → 23, each limited by data or by unobserved physics. | A relation among the 26 that is verified to better than its evidence budget. |
| H2 | Failed compositions fail in a structured way | **open, untested beyond a known case** | Electroweak M_W: the bare composition misses by 0.7% and the miss depends on the top mass (established physics, not found here). No second case located. | A near-composition whose residual correlates with a missing input, found without being told. |
| H1 | Laws share forms no known principle explains | **not supported** (and the cross-domain count is itself uninformative, see Correction after iteration 24) | 166 equations, 25 cross-domain classes, 9 power-law classes beyond plain proportionality. Each was attributed by hand to a known principle (table below). 0 unexplained. | A class with no known principle behind it, after a deeper literature check. |
| H0 | Parameters are draws from a prior | **not rejected** | Probe 005: nine masses consistent with log-uniform (p = 0.50, weak). | A candidate that beats a broad prior in confirm mode. |

## Qualification added after iteration 1

The pre-registered P-gate failed (`iterations/iter-01-report.md`): recall for
planted laws was 75% at noise 1e-3 (needed 80%), mostly near-ties between
shapes, and a blind search cannot see real 0.5% relations among four numbers
(baryon masses). **H4 and H1 remain "not supported", but the negative is
weaker than first stated: it is a negative from an instrument with limited
recall, and the single-number meter has no recall curve yet.** Also from
iteration 1: physics is special in how much dimensional analysis does (61%
of laws fixed by units, against 19% in a small chemistry/biology/economics
corpus), and atoms yield integer closures from a zero-parameter composition
rule while a two-parameter nuclear model does not.

## Correction after iteration 24

The first-pass count of cross-domain analogy classes (25 at 166 equations) equals its shuffled-label null (25.0 +- 0.9) and the real classes are *more* domain-concentrated than chance. Statements in this document that read the cross-domain count as evidence for shared structure across domains are withdrawn; the classes are still correctly mapped to known principles. See `iterations/iter-24-report.md`.

## Update after iterations 2-3

- Instrument: adequate for precise single-variable data (noise <= 1e-3, tie-aware recall 100%); at noise >= 1e-2 it can name a family, not a law.
- Exponent vocabulary: random dimensionally consistent monomials already give 92% integer or half-integer exponents (corpus 98.5%), so the vocabulary is not evidence of structure.
- ATLAS: level-filling operators (atoms 35/36 multiplicities, diatomics 8/8) work given the level order as input; nuclear magic numbers are not reproduced leak-free (iter-3 3N1).

## Update after iteration 8

- The numerology meter's recall curve (probe 048): detection of a planted 3-leaf formula is 100% at 1e-6 relative error, 70% at 1e-5, 25% at 1e-4, 5% at 1e-3. Every earlier meter statement about a constant measured worse than ~1e-5 reads "the meter could not have found a formula", not "none exists".
- The filling operator's ionisation-sign rule: content demonstrated for Z <= 54 (74-86% against 52-59% by chance), not past it (69% against a 95th percentile of 75% for Z = 55..86); with the actinide row, pooled over Z = 54..103: 72% against 70%, marginal (iteration 23).

## Analogy classes and their known explanations

Attribution is by the author of this repository and has not been checked
against the literature (prior-art pass is shallow).

| Class (166-equation corpus) | Members (examples) | Known principle |
|---|---|---|
| `y = C·x₁/x₂` (11 laws, 7 domains) | potential, phase speed, capacitance, activity, Eddington limit | any ratio; the class is the definition of a ratio, no content |
| `y = C·√(x₁/x₂)` (8, 5 domains) | orbital speed, oscillator ω, string speed, rms speed, Debye length | square root of an energy-like over an inertia-like quantity: energy balance, equipartition, virial |
| `y = C·x₁/x₂²` (4, 4 domains) | gravity and electric field, spherical intensity, flux | Gauss's law in three dimensions: inverse square from a conserved flux |
| `y = C·x₁x₂²` (11, 3 domains) | kinetic, spring, capacitor, inductor energy | quadratic energy of a generalised coordinate; mechanical–electrical analogy |
| `y = C·x₁x₂/x₃²` (2, 2 domains) | Newton, Coulomb | Gauss in three dimensions with source product |
| `x₁x₂ = C` (3, 2 domains) | λν = c, Δx Δp, ΔE τ | Fourier conjugate pairs (the first is just wave kinematics) |
| `1 − P` and `(1 − P)^(−1/2)` (11 laws, 4 domains) | time dilation, Lorentz factor, redshift, precession | weak-field GR reproduces the SR factor with v² → 2GM/r; Carnot's `1 − T_c/T_h` is a coincidence of form |
| `X·log P` (3, 2 domains) | Boltzmann entropy, rocket, isothermal work | each is ∫dx/x; additivity of independent factors |
| `x₁x₂/x₃`, `x₁x₂x₃^(−1)` (3, 2 domains) | Coulomb energy, cyclotron frequency, Fourier law | shape coincidence among unrelated laws |

The pattern is the interesting part: the structure that *is* shared maps onto
a small number of general principles (Gauss, quadratic energy, scale
invariance of logarithms, SR/GR correspondence), and the rest is
coincidence of form. This is consistent with the known picture and does not
suggest a new one.

## ZIP and the determinacy stop rule

| Measure | 50 equations | 166 equations |
|---|---:|---:|
| fixed by units up to one pure number | 62% | 61% |
| power law, one number plus exponents | 22% | 18% |
| genuine function of dimensionless groups | 16% | 20% |
| distinct pure numbers in the first two classes | 15 | 36 |
| compression `K` of `Ξ_g` (definition charged) | 0.6% | 0.2% |
| compression `K` of `v/c` | 1.2% | 1.4% |

The share fixed by units did not fall below 60% on growth. The 36 pure
numbers are all elementary (rationals, π powers, √2, √3, ln 2): geometry,
counting and convention, none measured.

`research-strategy.md` §7 said that if the residue is only rational numbers
and π, ZIP at formula level is finished. The residue here is slightly wider
(roots and a logarithm) but is of the same kind. **The stop rule is
triggered in spirit**, with these qualifications:

- the corpus is hand-chosen by one author and biased towards textbook
  closed forms, which is exactly where units do most of the work;
- 166 is still a sixth of the 1000-equation target;
- the conclusion is about closed-form equations. It does not touch operator
  level structure (D11: Maxwell as dF = 0, Poisson, symmetry groups).

**Recommended decision (yours):** stop ZIP at formula level; keep determinacy
and analogy as tools; decide D11 separately.

## What survives

- The instrument: meter, determinacy, analogy, ledger, tests, probe log.
- Two honest negatives (H4, H1) and one open question with a bound (H3: at
  best 26 → 23 on current hypotheses).
- A confirm-mode datum for Koide (Belle II, +0.9σ), which is what makes
  probe 003 the only live lead.

## Decisions needed from the owner

1. Stop ZIP at formula level (recommended), or grow the corpus to 1000 first?
2. Go on to D11 (operator corpus), or move the effort to ATLAS composition?
3. Replace the unsourced PDG-era values in the ledger (needs a PDG source the
   web tool could not return).
