# Critical review after 43 iterations (2026-12-06)

Question from the owner: if this were done as mathematics and physics should be done, what is missing, what was skipped, and is the work too multi-directional?

Short answer: yes, too many directions, and for a specific reason. **The project studied the surface of physics (solved formulas, as strings) with statistics, while the structure physics is known to share lives one level down, in the generators of those formulas.** Because there was no formal definition of "shared structure", every thread could be opened and none could be finished.

## 1. What a mathematician would ask first: definitions

| Missing | Why it matters | Consequence so far |
|---|---|---|
| A definition of "seed" and "shared structure" that a computation can decide | without it no result can confirm or refute the idea | hypotheses H0-H4 are prose; verdicts are "not supported", never "refuted" |
| One measure used everywhere | results in different units cannot be added up | accuracy, p-values, rms, recall and counts were all used; nothing accumulates |
| Nulls before claims | a share means nothing without the share chance gives | found twice late: the cross-domain count (iteration 24) and the unit-fixed share (iteration 44, below) |
| Independent samples | laws derived from one parent are one observation, not many | 166 equations are far fewer independent facts; no derivation graph of laws exists |
| A sampling frame for the corpus | the analyst chose the laws | selection cannot be separated from structure |

A candidate for the one measure: **description length**. For each law, how many bits does it take to write it down given (a) nothing, (b) the units of its quantities, (c) a symmetry group, (d) a parent equation. The differences are "bits explained by units", "bits explained by symmetry", and so on. Everything the project measured could be restated on this one axis, and it is the precise version of the original "ZIP" idea that was dropped at iteration 1.

## 2. What a physicist would say is missing: the generators

Physics already has an account of why its laws look alike. The project did not model any of it.

1. **Symmetry.** Dimensional analysis is the statement that laws do not change when units are rescaled: a symmetry (a scaling group), and Buckingham's dimensionless groups are its invariants. It is the weakest member of a family. Rotations, translations, boosts (Galilean or Lorentz), gauge transformations and permutations of identical particles constrain laws much more (Noether, Wigner). The natural next step after "what do units fix" is "what does each further symmetry fix", and the pi's and halves of finding F002 are what integrating over rotations and quadratic forms produces. No group appears anywhere in `src/seed`.
2. **Equations of motion, not their solutions.** Newton's gravity, Coulomb's law, spherical intensity and flux share the inverse square because all four solve the same equation (Laplace/Poisson in three dimensions). The corpus holds the four solutions and counts them as four observations; the law is one. Kinetic, spring, capacitor and inductor energy are one quadratic form. A corpus of differential equations and Lagrangians (the "operator corpus", D11 in the plan) was the planned remedy and was never started. It is the largest single omission.
3. **The action principle and field content.** The nearest thing physics has to a "seed" is known: a symmetry group, a list of fields with their representations, and the rule to keep only the simplest allowed terms. For the Standard Model that leaves about 19 to 26 numbers. The ledger (26 inputs) touched this and stopped.
4. **Scale.** Why coefficients are of order one, why power laws appear, why few quantities matter in each regime: universality and effective theories (renormalisation group). This also predicts the F001 contrast with biology and economics, where scales are not separated. Not referenced anywhere.
5. **Limits between theories.** Laws are related by limits of constants (c to infinity, hbar to 0, G to 0: the "cube of theories"). The corpus is flat: it does not know that Newtonian gravity is a limit of general relativity. This is a real, known structure among laws and it was not represented.

## 3. Prior art that was skipped

The prior-art pass was shallow by the project's own admission. Items that bear directly on the work (from memory, to be verified before citing):

- Udrescu and Tegmark, "AI Feynman" (2020): symbolic regression that uses units, symmetry, separability and compositionality, on a public set of 100 equations from the Feynman Lectures (plus 20 harder ones). It is both the closest method and a ready **independent corpus** assembled by other people.
- Lin, Tegmark and Rolnick (2017), on why physical laws are simple: low polynomial order, locality, symmetry.
- Feynman Lectures, vol. II ch. 12, "the same equations have the same solutions": the analogy observation, with its explanation.
- Duff, Okun and Veneziano (2002), on how many dimensional constants are fundamental: the status of the dimension system that F001 depends on.
- Wigner (1960); Noether (1918); Buckingham (1914); Bridgman (1922); Barenblatt on scaling.

## 4. What the review found when it applied its own advice (iteration 44)

Two confounds of F001 were tested (`experiments/2026-12-06-iter44/`):

- **Vocabulary null.** Random sets of symbols drawn from the physics corpus's own vocabulary, with the same sizes as the laws, are unit-fixed 60.2% of the time once they admit any dimensionless group; real laws 61.4%. **The 61% is a property of the vocabulary of physical quantities, not of the laws.** F001 is narrowed accordingly. Outside physics the real laws are *less* unit-fixed than random sets from their vocabulary (19% against 40%).
- **Constants as quantities.** No effect: setting each law's dimensional constants to 1 leaves the share at 61.4%, and laws without any dimensional constant are fixed 68% of the time.

So the strongest lead of iteration 43 does not survive in the form stated. What survives is a statement about quantities: physical quantities occupy a low-dimensional lattice of dimensions with small integer coordinates, densely enough that almost any consistent combination is nearly fixed. Why that lattice exists is the symmetry question of section 2.

## 5. Multi-directionality: what to stop

| Thread | Bears on the central question? | Recommendation |
|---|---|---|
| Numerology meter on CODATA | yes, negatively; closed with measured power | stop (F003) |
| One-variable law search, MDL | instrument only | freeze |
| Atoms, nuclei, molecules, ionisation rule | no: refits textbook quantum mechanics | stop |
| Moseley fits | no: recovers a known correction | stop |
| Koide | known relation, no new data possible here | stop |
| Analogy classes | yes, negatively | closed (F004) |
| Determinacy by units | yes; narrowed to a vocabulary property | continue, one level down |

Eleven of the twenty iterations 24-43 went to Moseley (30-38, 40, 41), which cannot answer the project's question whatever its outcome. Iterations were also short (seconds of computation, thresholds chosen without a reference value), so the count of iterations overstates the depth.

## 6. A single line of work

1. Fix the definition: structure = bits of description saved; seed = the smallest generator set that reproduces the corpus.
2. Fix the corpus: an independent, frozen list (the AI Feynman set is the first candidate), plus a derivation graph so that derived laws are not counted as independent.
3. Measure in layers, each with its null: units (done; equals the vocabulary null), then symmetry, then parent equations.
4. Only then ask whether anything is left over that known principles do not pay for. That remainder, if any, is the project's actual subject.

## 7. Status after iterations 45-56 (appended 2026-12-06)

Steps 1 to 3 of the line of work were started: the definition and measures are in `definitions.md`; the independent corpus is the 100 Feynman equations plus the 20 bonus equations (dimensions assigned by me); layer 1 (units) was measured in two ways (iterations 46, 56) and layer 2 (a dictionary of repeated pieces) in four (47-49, 51, 54-55). Findings changed: F001 withdrawn, F002 uninformative, F005 added and narrowed. Layer 3 (symmetry, equations of motion, parent laws) has not been started, and it is where the review expected the explanation to lie.
