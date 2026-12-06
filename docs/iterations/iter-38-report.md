# Iteration 38 report (2026-12-06)

Plan: [`iter-38.md`](iter-38.md). Output: `experiments/2026-12-06-iter38/output-iter38.txt`. Probe 085.

K-alpha2, Z = 20..80: rms 0.066%, s = 0.78, b = 1.63e-05, i.e. 0.76 x the K-alpha1 value (2.15e-05). Gate (within a factor of 1.5): **pass**.

## Reading

- All three K lines now give b between 1.6e-05 and 2.2e-05 with s between 0.76 and 1.32; the two lines from the same 2p shell differ by 24%, more than the grid step (about 5%) and more than the resampling spread of iteration 37. So the K-alpha1 and K-beta1 agreement to the grid step was partly luck, and the honest statement is "K lines agree within about 25%", not 5%.
- K-alpha2 has a larger rms than K-alpha1 would be expected to need (0.066% against 0.095% for K-alpha1 over the same range: actually lower), so the two spin-orbit components are fitted about equally well by different b: the coefficient absorbs fine-structure differences, which supports reading b as an effective parameter.
- Corrects the wording of iterations 34 and 37 in the summary: "within the 5% grid step" is replaced by "within about 25% across three K lines".

## Next

```mermaid
graph TD
  I38([iter 38]) --> N1[39 owner decisions 1-3; stop the Moseley thread here]
```
