# Iteration 8 report (2026-12-06)

Plan: [`iter-08.md`](iter-08.md). Output: `experiments/2026-12-06-iter8/output-iter8.txt`. Probes 047-049.

| Node | Result | Gate |
|---|---|---|
| 8U2 frozen rule, Z = 54..85 | 22/32 = 69%; baseline 95th percentile 75% | **fail**, not above chance |
| 8U3 meter recall curve | detection (corrected p < 0.05) of a planted 3-leaf formula: 0% at relative measurement error 1e-2, 5% at 1e-3, 25% at 1e-4, 70% at 1e-5, **100% at 1e-6**; false alarms 5% (2 of 40, the same at every u because the p-value does not depend on u) | curve; "usable" only at 1e-6 (and almost at 1e-5) |
| 8U5 unique shapes | counting each distinct exponent vector once (37 vectors, 81 exponents): +-1 share 50.6%, integer/half-integer 95.1% | reported |

## Reading

- **The numerology meter is blind above ~1e-5 precision.** With 258,568 four-leaf values in the search window, a formula must be matched to about six significant digits to stand out from chance. That bounds every earlier meter statement: for constants measured to 1e-3 or worse (G to 2e-5, the strong coupling to 1e-2, the weak mixing angle to 1e-3), "no formula found" means the meter could not have found one, not that none exists. This corrects the strength of the first-pass meter verdict (pass-one verdicts H3/H4 depend on it only where the constant's precision is below 1e-5).
- **The sign rule does not extend to rows 6-7.** The failure is concentrated in the lanthanides (Z = 57-64, five wrong) and the 5d series. That is where f electrons and relativistic effects are known to break one-electron filling; Madelung also misplaces La, Ce, Gd and Pt-Au configurations. The iter-7 reading "the rule has content" stands for Z <= 54 only; the claim is now: *content up to the fourth period and part of the fifth, none demonstrated past Z = 54.*
- **The +-1 excess shrinks when each shape is counted once** (72% over equations, 51% over distinct vectors, against 40% in the matched null): much of the earlier excess was repetition of a few simple laws. A residual 10 points remains; not interpreted.
- The false-alarm rate is a function of the search, not of the data's precision. The code's `rel_uncertainty` argument only affects the evidence budget reported, not the p-value.

## Next

```mermaid
graph TD
  I8([iter 8 done]) --> V1[9V1 re-run the first-pass meter targets with their precision: which constants are above the 1e-5 line]
  I8 --> V2[9V2 meter v2: use the measurement error in the match window, not only the nearest value]
  I8 --> V3[9V3 lanthanides: add the f-block rule with a frozen predicate, test on actinides only]
  I8 --> V4[9V4 prior art re-check: Slater, Madelung, and sign-of-IE-change rules are textbook - write what is genuinely new]
  V1 --> G{any constant is both above the line and matched}
  V2 --> R9[iteration 9 report, PR]
  V3 --> R9
  V4 --> R9
  G --> R9
```
