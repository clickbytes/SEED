# Iteration 19 report (2026-12-06)

Plan: [`iter-19.md`](iter-19.md). Output: `experiments/2026-12-06-iter19/output-iter19.txt`. Probe 066.

Question revisited from the owner's first request: once units have fixed a law up to one number, what do those numbers look like?

| 102 FIXED laws, 29 distinct values | share |
|---|---:|
| exactly 1 | 54.9% (56) |
| simple rational (denominator <= 4) | 20.6% (21), of which 1/2 in 13 laws |
| contains pi | 18.6% (19), e.g. 1/(4 pi) in 3, 4 pi in 2, 3/(8 pi) in 2 |
| square root | 2.9% (3) |
| other | 3.0% (3) |

Without definitions and identities (79 laws): 51% are 1, 23% simple rationals, 20% contain pi, 4% a square root.

Registered prediction (share of 1 above 40%, share with pi or square root below 30%): **confirmed** (55% and 22%).

## Reading

- **The pure numbers in physical laws are overwhelmingly 1, 1/2 and simple multiples of pi**: 94% of laws in the corpus fall into those classes (1, simple rationals, pi-containing). A null of random products and quotients of small integers and pi gives 6% ones, 42% small rationals and 34% larger rationals, so the corpus is far simpler than a generator without a preference for simplicity. The null is crude and not a model of how laws arise, so the difference is described, not tested.
- **Convention dependence is real but not the main source of pi.** Whether a coefficient is 1 or 1/(4 pi) depends on the system of units (Gaussian against SI) and on whether hbar or h is used; only 4 of the 19 pi-containing laws contain the SI constants epsilon_0 or mu_0 (iteration 20); the other 15 carry pi from geometry (circles, spheres, solid angles), so the convention accounts for a minority of the pi's, though it raises their rate (36% against 16%). The census is a statement about the corpus as written in SI, not about nature.
- **Selection.** The corpus was assembled by the project (textbook laws, one author), so "simple" is partly a property of what gets taught. This corrects nothing in earlier verdicts; it is one more reason to treat the 61% FIXED share as a property of textbook physics.
- Nothing here points to a distribution or scalar structure for the numbers beyond "mostly 1, 1/2, pi-multiples", which is what the owner's first guess about a pattern in the numbers would have to explain, if it were to be pursued.

## Next

```mermaid
graph TD
  I19([iter 19 done]) --> G1[20G1 release v0.2 with changelog]
  I19 --> G2[20G2 convention-free census: rewrite the corpus in natural units, rerun the census]
  I19 --> G3[20G3 wait for the owner on decisions 1-3]
  G1 --> G4[20G4 final graph for the owner]
  G2 --> G4
```
