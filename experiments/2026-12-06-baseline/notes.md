# 2026-12-06 — baseline: what known structure already buys

**Question.** On a 50-equation corpus, how much does naming a known shared
sub-structure actually save, once the definition is charged?

**Method.** `seed report` (output in `output.txt`): corpus validation, shape
mining, then `seed.metrics.rewrite` for the two best-known composite
parameters, `Xi_g = GM/(rc²)` and `beta = v/c`.

**Result.**

| candidate | entries shortened | coverage P | reduction K | K without definition |
|---|---:|---:|---:|---:|
| `Xi_g = G*M/(r*c**2)` | 2 / 50 | 4.0% | 0.6% | 2.8% |
| `beta = v/c` | 4 / 50 | 8.0% | 1.2% | 2.6% |

Mining ranked six shapes with spread ≥ 2. None spans more than one domain.
The top three are `v/c` (4 entries), `1 - v²/c²` (3) and `GM/r` (3).

The ATLAS additive-composition baseline makes 2 predictions out of 16 possible
targets, is 1.1% off on the iron atom's mass (the mass defect it ignores by
construction), is wrong by a factor of 5 on H₂ binding energy, and fails all
three discriminations: it cannot separate diamond from graphite, or
ferromagnetic from paramagnetic iron, because it reads composition only.

**Reading.** The textbook example that motivated the ZIP hypothesis —
`Ξ_g` carrying a family of gravitational formulas — buys **0.6%** on this
corpus once its own definition is paid for, and touches 2 entries. That is the
bar. A candidate structure is only interesting if it beats this, and the gap
between `K` and `K without definition` is exactly the illusion the metric
exists to remove.

**Caveats.** 50 equations is too small for the coverage figure to mean much,
and the corpus was written by hand, so which shapes recur partly reflects
which formulas were entered. Substitution is structural, so a differently
distributed form of the same expression is missed and counted as unchanged —
this *under*-reports compression, which is the safe direction.

**What would change the conclusion.** A shape with spread ≥ 3 spanning three
or more domains, not tagged `definition` or `identity`, with positive `K` after
the definition is charged. Stage 4 of the roadmap is to grow the corpus to
~150 entries and look for one.
