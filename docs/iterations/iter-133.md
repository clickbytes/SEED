# Iteration 133 plan (2026-12-07): replication of F005 and F006 on corpora assembled by other people

Item 5 of [`../review-128.md`](../review-128.md), section 7. Written and committed before any statistic of the new formulas; the rules below are frozen in two steps (this plan; then a freeze script that computes the nulls and the power without touching the real statistic).

## The new source

Constantin, Bartlett, Desmond and Ferreira (arXiv 2408.11065v2, Phil. Trans. R. Soc. A 384, 2026) publish their corpora with their code at `github.com/andrei-const/physics-formulae-patterns` under CC0 (read in the paper's data statement; the repository listing and licence read through the GitHub interface on 2026-12-07, commit 2aa199b). Three of their four corpora are in it: the 100 Feynman formulas (the same as ours, not used), 41 expressions from Wikipedia's "List of Scientific Equations Named after People" (the paper says 78; the file holds 41) and 70 inflaton potentials from the Encyclopaedia Inflationaris. The fourth corpus (the Cambridge Handbook of Physics Formulas, 852 expressions) is not in the repository. Stored in `data/physics-formulae-patterns/` with SHA-256 sums.

These are independent of ours in a way QUDT and our Wikipedia lists were not: the formulas were selected and transcribed by other people for a different question. They carry no dimensions (no units column), so the tests that need dimensions (F007, F008 beyond pi counting) cannot be run; F005 and F006 can.

## Preparation (done before this plan, no statistic of the formulas)

`experiments/2026-12-07-iter133/prep133.py` parses the formula column with sympy (python syntax; `lambda`, a keyword, renamed; `sech`, `csch` defined). Result: Wiki 41 of 41; Inflation 64 of 70, the six failures being unbalanced parentheses in the source file (rows CNAI 21, CNBI 22, TMI 29, CNCI 43, HBI 51, SATI 57) which are **excluded and not repaired by hand**. 105 of 111 rows parse (94.6%). Sizes: Wiki 568 nodes, Inflation 1,544 nodes.

## Tests

- **T2 (F005, shape-level transfer; gated if powered).** The shape-level dictionary learned on the 100 Feynman formulas (`learn` of iteration 54 without change) is applied to each new corpus and to the two pooled; null: 1,000 operator-label shuffles of the target corpus (`shuffle_ops` of iteration 54). Gate T2: pooled nodes saved above the 99th percentile of the null.
- **T3 (F006, exact limit links within each corpus; gated if powered).** `links` of iteration 61 without change; null 300 popularity-preserving relabellings of the pooled corpus (amended before the freeze run: the plan said 1,000, but one draw takes 35 s because every draw needs about 600 symbolic limits, so 1,000 would take about 50 minutes on ten workers); gate: more links than the null maximum.
- **Secondary, not gated, labelled so in the output:** (a) the share of the T2 saving that comes from the single most used entry, per corpus (in QUDT 292 of 322 nodes came from one quotient shape); (b) the within-corpus saving of the new corpora against its null; (c) the reverse transfer (dictionary learned on each new corpus applied to the 100 Feynman formulas).

## Power, frozen before the real statistic (`freeze133.py`)

Gate rule of iteration 122: a test is gated only if its power at the effect of the first source is at least 0.80; otherwise it can neither pass nor fail and is reported with its number. Effect of the first source: T2 24 of 488 nodes (4.9%) on the bonus formulas; T3 4 links in 120 formulas (0.033 per formula). Power: the probability that a Poisson count with that mean exceeds the frozen null threshold.

## Reading fixed in advance

- All gated tests passed: F005 and F006 hold on a source assembled by others, with the usual restrictions (formulas, not laws; closed-form, no derivatives or integrals).
- T2 passed and almost all of it is one entry: reported as such, as in iteration 122; "generic algebra" is the reading until a test separates it.
- A gated test not passed: stated as a failure of replication on this source; F005 or F006 is narrowed.
- T3 not gated for power: reported with its number, no verdict.
- This is one run; failures and successes alike go to the finding files and `negatives.md`.

## Amendment (before the freeze run, same day)

- T3 null reduced from 1,000 to 300 relabellings (reason above). The resolution of the T3 gate is therefore 1 in 301.
- **Disclosure:** while timing one draw I also ran `links` once on the real pooled corpus (Wiki and Inflation together) and saw its count, **2 links**, before the freeze script ran. The freeze script does not use the real count (the nulls and the power depend only on the null draws and on the first source's rate), so the gates are unchanged, but the number was seen before the freeze and the report says so. The T2 real statistic has not been looked at.
