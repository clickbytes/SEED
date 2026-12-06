# Iteration 28 report (2026-12-06)

Plan: [`iter-28.md`](iter-28.md). Output: `experiments/2026-12-06-iter28/output-iter28.txt`. Probe 076.

On the 31-equation chemistry, biology and economics corpus (3 domains, 6 analogy classes): real cross-domain classes 5 against a shuffled mean of 4.72 (sd 1.03; +0.3 sd); concentration ratio 0.778 against 0.774 (sd 0.093; +0.0 sd). Registered prediction (no distinguishable difference): **confirmed**.

## Reading

The shuffled-label control has no power here either: with 6 classes and 3 domains the count is saturated by class sizes, so the result is neither for nor against form sharing. Its use is as a check that the engine and the control behave the same way on a different corpus, which they do. The one piece of physics-specific information remains iteration 27's: within physics, with domains balanced, forms are more domain-specific than chance.

## Next

```mermaid
graph TD
  I28([iter 28]) --> R1[29R1 final summary for the owner: one page, what is established, what failed, what is open]
  R1 --> R2[30R2 pause: wait for owner decisions 1-3; no more experiments without them]
```
