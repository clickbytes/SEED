# Iteration 82 report (2026-12-06)

Plan: [`iter-82.md`](iter-82.md). Output: `experiments/2026-12-06-iter82/output-iter82.txt`. Probe 122.

## Registered reading: failed by design

The registered count (formulas still containing pi after the substitution) is the same for every coefficient c, because pi cancels whatever c is: all six values tie in all three cases. By the plan's rule a tie is a failure, and the cause is a **design error of mine**: the metric could not see the coefficient. What it does show, independent of c:

| constant | formulas with it | with pi before | with pi after absorbing one pi into the constant |
|---|---:|---:|---:|
| epsilon | 34 | 20 | 15 |
| G | 32 | 14 | **23** (more) |
| h | 20 | 14 | 9 |

## Post hoc reading (b): numeric atoms (numbers and pi) over the formulas, which depends on c

| constant | before | c = 1 | 2 | 3 | 4 | 6 | 8 | minimum |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| epsilon -> 1/(c pi k) | 171 | 152 | 163 | 164 | **151** | 162 | 165 | c = 4, by one atom over c = 1 |
| G -> g/(c pi) | **145** | 168 | 176 | 181 | 173 | 177 | 178 | none: every substitution is worse than Newton's G |
| h -> c pi hb | 94 | 79 | **75** | 85 | 82 | 85 | 84 | c = 2 |

## Reading

- **h: supported.** Replacing h by 2 pi hbar removes the most numbers (94 to 75) and 2 is the best coefficient: the pi that travels with h is a cycle. Known (it is why hbar exists), now counted.
- **epsilon: weak.** The Coulomb constant (c = 4) is the best of the six, but by one atom over c = 1, and 15 of 20 formulas still contain pi afterwards. The sphere is hidden in epsilon only in the point-source laws.
- **G: the post hoc reading of iteration 81 was wrong as a general statement.** Putting a pi into G makes the corpus worse for every coefficient (145 to at least 168), and more formulas contain pi afterwards (14 to 23). Newton's G is already the "Coulomb-constant" form: point-mass laws have no pi, and 4 pi G or 8 pi G appear only in the field and cosmology equations. The sphere is there, but on the other side: gravity is written unrationalised, electromagnetism in SI is written rationalised. The two conventions are opposite, which is why epsilon carries 4 pi in point laws and G carries it in field laws.
- So the geometric picture survives in a more exact form: **a 4 pi appears whenever a law connects a point source to a field through a sphere; whether it shows up in the point law or in the field equation is a human convention about the constant** (rationalised or not). That convention, not nature, decides where the pi is written. It is the content of Gauss's law.

## Next

```mermaid
graph TD
  I82([iter 82: h carries a cycle; epsilon weakly a sphere; G reading corrected]) --> I83[83 convention test: in each formula pair point law / field law, exactly one of the two carries 4 pi; registered on electromagnetism and gravity pairs]
  I83 --> I84[84 dimension of space: n-sphere coefficients for line and plane sources]
```
