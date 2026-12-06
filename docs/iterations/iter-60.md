# Iteration 60 plan (2026-12-06): a family corpus, and recall of the limit finder against it

Iterations 58 and 59 left the limit finder without a test of power. This iteration writes the data it needs: a hand-written corpus of **theory families** (a parent law, the limit that gives its child, and the child), `src/seed/corpus/families.py`. The ground truth (which child follows from which parent by which limit) is written from textbook knowledge and fixed here, before the finder is run on it.

**Finder:** for every parent, every symbol z and both directions (z -> oo and z -> 0 from above), compute the limit with sympy and look for an exact match (variable names included) among the right-hand sides of: the family corpus (parents and children), the repository's own 166 equations, and the 120 Feynman and bonus formulas (distractors; those use different symbol conventions and rarely match exactly).

**Registered targets:** recall (true pairs found / pairs in the corpus) at least 70%; precision (true links / all links found for the family parents) at least 70%. Failures of the finder (limit not evaluated, a child present but not matched because of a differently written equivalent form) are listed one by one with the reason.

Notes: the corpus is written by me, the same person who wrote the finder, so this measures that the finder does what it is meant to do, not that nature has this structure. Two-constant limits (van der Waals to the ideal gas) are not single limits and are written as chains (one limit per step).
