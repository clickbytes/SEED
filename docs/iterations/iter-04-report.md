# Iteration 4 report (2026-12-06)

Plan: [`iter-04.md`](iter-04.md). Output: `experiments/2026-12-06-iter4/output-iter4.txt`. Probes 036-038. All negatives: [`../negatives.md`](../negatives.md).

| Node | Result |
|---|---|
| 4Q1 level order | the Madelung order of all subshells with n <= 7, l <= 3 is reproduced by sorting n + alpha*l for **every alpha in (2/3, 1)** (16.7% of [0, 2]); below 2/3 4f comes too early, at 1 or above 3d and 4p swap. One parameter, a clean window |
| 4Q2 Woods-Saxon | A = 208 neutrons, literature V0, r0, a, spin-orbit strength scanned 0..40: **no exact set**. Best (C = 33) gives {2, 8, 20, 50, 82, 126}: six of seven, 28 missing. **FAIL** |
| 4Q3 like-for-like null | corpus integer/half-integer 98.5% against 93.8% for matched-size random dimensional monomials; +-1: 72% against 40% |
| 4Q4 negatives | [`docs/negatives.md`](../negatives.md) |

## Reading

- **Where the level order comes from, in part.** The "Madelung rule" is a window in a one-parameter family `n + alpha*l`. The window is 1/3 wide: alpha = 0.7 to 0.99 all work. That turns a memorised rule into a statement about one number, and the ordering of 22 subshells then needs one number instead of a list. That is a compression of an *input*, but a small and standard one (textbook Madelung/Klechkowski rule, here written with a free exponent), so it is not a new finding. Caveat: the family was proposed after knowing the answer, so it is explanatory, not predictive; the physical reading (screening grows with l, centrifugal penalty) is textbook.
- **Nuclei remain unreproduced.** Three attempts (HO two-parameter, top-k gaps, Woods-Saxon with relative gap) never give the seven closures without the answer. The shell model works by choosing the spin-orbit strength to make 28 and 50 open; that is fitting, and the leak-free tests say so.
- **Exponents.** At matched size, the corpus still exceeds the null in integer share by 5 points and in +-1 share by 32 points. The +-1 excess is the one residue in the exponent analysis; plausible cause: physics laws are written in simple ratio and product forms. Not a structure claim.

## Next

```mermaid
graph TD
  I4([iter 4 done]) --> R1[5R1 predictive test of n + alpha l: ionisation-energy jumps for Z <= 36]
  I4 --> R2[5R2 nuclei: 28 specifically, which term opens it, and is it 2 parameters or 3]
  I4 --> R3[5R3 formula-length vs exponent: does the +-1 excess survive a description-length control]
  I4 --> R4[5R4 first outside-physics operator probe: boolean/graph composition]
  R1 --> G{predicts held-out Z}
  R2 --> G
  R3 --> R5[iteration 5 report, PR]
  R4 --> R5
  G --> R5
```
