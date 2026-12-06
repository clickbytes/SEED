# Iteration 24 report (2026-12-06)

Plan: [`iter-24.md`](iter-24.md). Output: `experiments/2026-12-06-iter24/output-iter24.txt`. Probe 073.

## Result

| statistic | real corpus | domain labels shuffled (500 / 200 shuffles) |
|---|---:|---:|
| classes with members from >= 2 domains | 25 | mean 25.0, sd 0.9, 95th percentile 26 (76% of shuffles reach 25) |
| mean (distinct domains / members) per class, 26 classes | 0.746 | mean 0.829, sd 0.029 (real is 2.9 sd lower; 0 of 200 shuffles as low) |

**Registered prediction violated**: the real count of cross-domain classes is not above the shuffled 95th percentile; it equals the null mean.

## What this changes

- **"25 cross-domain analogy classes" was not evidence of anything about domains.** The count is set by how many classes have at least two members and how many domains the corpus has; it is the same when domain labels are random. The first-pass analogy verdict that shared forms recur across domains therefore rests on a statistic with no power. This weakens H1's "shared forms across domains" reading (it already mapped every class to a known principle; now the counting itself is shown to carry no information about domains).
- **The second statistic points the other way**: forms are *more* concentrated in single domains than chance, not less (0.746 against 0.829). Equations of one field (for example electromagnetism with 33 entries, mechanics with 27) share forms with each other more than forms are shared between fields. That is the opposite of a cross-domain unity signal, though a corpus written by one author in textbook domains would produce it by itself.
- **Consequence for the project's claims:** the headline numbers "25 cross-domain classes" and "9 non-trivial" in earlier documents are retained as counts but must not be cited as evidence of unity; `verdicts.md` and `summary.md` now say so. The determinacy result (61% fixed by units) is unaffected.
- This is the control that should have been in the first pass. It is recorded in `negatives.md`.

## Next

```mermaid
graph TD
  I24([iter 24 done]) --> M1[25M1 re-derive the analogy claims with the shuffle control built in: report each class with its shuffle p]
  I24 --> M2[25M2 domain-balanced corpus: equal numbers per domain, rerun both statistics]
  I24 --> M3[25M3 propagate the correction: docs/directions.md and concept.md pointers]
  I24 --> M4[25M4 owner checkpoint refresh]
```
