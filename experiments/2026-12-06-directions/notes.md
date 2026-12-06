# 2026-12-06 — which directions are missing?

**Question.** Three informal guesses about the constants ("they form a
scalar", "they have a distribution", "number them 1, 2, 3, 4"), plus two
things the existing tools cannot measure. What does each give when run against
real numbers with a null model? The analysis built on these runs is in
[`docs/directions.md`](../../docs/directions.md).

**Scripts and outputs.**

| Script | Output | Reads |
|---|---|---|
| `constant_patterns.py` | `output-constant-patterns.txt` | `data/codata-2022/allascii.txt` |
| `numerology_meter.py` | `output-numerology-meter.txt` | nothing |
| `determinacy.py` | `output-determinacy.txt` | the corpus |
| `composite_parameters.py` | `output-composite-parameters.txt` | `data/codata-2022/allascii.txt` |

```powershell
.venv\Scripts\python.exe -I experiments\2026-12-06-directions\constant_patterns.py data\codata-2022\allascii.txt
.venv\Scripts\python.exe experiments\2026-12-06-directions\numerology_meter.py
.venv\Scripts\python.exe experiments\2026-12-06-directions\determinacy.py
```

## Results

### Scalars

| Set of constants | Independent pure numbers |
|---|---:|
| `c G ħ k_B e ε₀ m_e m_p` | 3 |
| the same plus `h μ₀ σ_SB` | 6 |

The first three are α, m_p/m_e and G m_e²/(ħc) = 1.75×10⁻⁴⁵. The extra three
evaluate, from CODATA values, to 6.2831853, 1.0000000 and 0.1644934: 2π, 1 and
π²/60. `k_B` enters none of the physical three.

### Evidence budget (bits = log₂ of value over standard uncertainty)

| Quantity | Relative uncertainty | Bits |
|---|---:|---:|
| electron g factor | 1.8×10⁻¹³ | 42.3 |
| m_p / m_e | 1.7×10⁻¹¹ | 35.7 |
| 1/α | 1.5×10⁻¹⁰ | 32.6 |
| m_n / m_p | 4.0×10⁻¹⁰ | 31.2 |
| m_μ / m_e | 2.2×10⁻⁸ | 25.4 |
| G | 2.2×10⁻⁵ | 15.4 |
| m_τ / m_e | 6.6×10⁻⁵ | 13.9 |
| weak mixing angle | 1.0×10⁻³ | 9.9 |

### Distribution

| Sample | n | χ² vs Benford | p | χ² vs uniform digits |
|---|---:|---:|---:|---:|
| all CODATA rows | 355 | 12.94 | 0.114 | 261.0 |
| distinct mantissas | 296 | 8.69 | 0.369 | 207.2 |
| dimensionless rows | 93 | 7.51 | 0.482 | 68.3 |

Under seven arbitrary changes of units the χ² against Benford ranges from 8.3
to 20.0 (median 13.5; the 5% line is 15.5), against 83 to 197 for uniform.

Nine charged-fermion masses span 5.53 decades. Log-uniform null: KS = 0.292,
p = 0.50.

### Ordinal structure

| Test | Statistic | Against random |
|---|---|---|
| nine masses as an evenly spaced ladder | CV of log-steps 0.78 | 42% of random ladders are at least as regular |
| geometric in generation number | m₂²/(m₁m₃) = 12.30, 4.32, 0.45 (leptons, up, down) | would be 1 |
| integer powers of one ε | best ε = 0.474, rms distance from integers 0.171 | 45% of random sets do as well after the same scan |
| Koide, charged leptons | Q = 0.6666605 ± 0.0000068; (Q − 2/3)/σ = −0.91 | single-formula chance 1.8×10⁻⁵ |

Koide in its phase form, √m_n = M(1 + A cos(δ + 2πn/3)): A = 1.414201
(√2 = 1.414214), δ = 0.222230 ± 0.000008 (2/9 = 0.222222). The tau mass it
predicts from e and μ alone is 1776.969 MeV; measured 1776.86 ± 0.12
(+0.9σ). On quark triplets Q = 0.849 (u,c,t), 0.731 (d,s,b), 0.669 (c,b,t),
0.567 (u,d,s), 0.459 (s,c,b).

### Running couplings (one loop)

| Model | Smallest spread of 1/α₁, 1/α₂, 1/α₃ | At |
|---|---:|---|
| Standard Model | 4.19 | 10¹⁴ GeV |
| supersymmetric content | 1.15 | 10¹⁶ GeV |

From 50.4 at the Z mass in both cases.

### Numerology meter

Grammar: leaves 1–9, π, e; operators + − × ÷ ^; up to four leaves; 4.0 bits
per token.

| Target | Leaves | Candidates nearby | Best formula | Rel. error | Bits won − paid | p(chance) |
|---|---:|---:|---|---:|---:|---:|
| 1/α | 3 | 335 | 9 + 2⁷ | 2.6×10⁻⁴ | −8.1 | 0.242 |
| 1/α | 4 | 16,251 | 6 + (5/e)⁸ | 3.0×10⁻⁵ | −13.0 | 0.757 |
| m_p/m_e | 3 | 214 | 6π⁵ | 1.9×10⁻⁵ | −4.3 | 0.009 |
| m_p/m_e | 4 | 11,039 | 6π⁵ | 1.9×10⁻⁵ | −12.3 | 0.437 |

Corrected for choosing the best size afterwards: 0.551 for 1/α, 0.027 for
m_p/m_e. A random number near either target is matched to about 2×10⁻⁵
(median) by some four-leaf formula; a 1-in-1000 match needs better than about
2×10⁻⁸. Positive control: a target planted as 5^π − e³ is recovered exactly
with p = 0.0000. Lenz's 6π⁵ is now 10⁶ standard uncertainties from the
measured value.

### Determinacy and analogy (50-equation corpus)

| Class | Equations | Share |
|---|---:|---:|
| fixed by units up to one pure number (k = 1) | 31 | 62% |
| power law, k ≥ 2: one number plus rational exponents | 11 | 22% |
| genuine function of dimensionless groups | 8 | 16% |

Of the 31, 11 are definitions or identities and 20 are laws, solutions or
approximations. Fifteen distinct pure numbers occur; none is measured.

Forms shared across domains: 6 power-law (3 beyond plain proportionality or a
plain product) and 1 non-power-law, `√(1 − P)`, which appears inside 5 laws in
2 domains. `seed mine` on the same corpus: 0.

### Composite parameters ("what if they are components of others?")

| Relation | Predicted | Measured | Off by |
|---|---:|---:|---:|
| M_W from α, G_F, M_Z — composition alone | 80.939 GeV | 80.377 | +0.70% |
| … with α at the right energy | 79.966 | 80.377 | −0.51% |
| … with the top-quark correction | 80.504 | 80.377 | +0.16% |
| … full calculation (literature) | 80.357 | 80.377 | −0.03% |
| sin²θ_W from unification, known particles | 0.2076 | 0.2312 | −10.2% |
| sin²θ_W from unification, supersymmetric content | 0.2309 | 0.2312 | −0.1% |
| Cabibbo angle from √(m_d/m_s) | 0.2236 ± 0.011 | 0.2243 ± 0.0008 | −0.3% |

The measured M_W is the CODATA W/Z mass ratio 0.88145 ± 0.00013 times M_Z.
Electric charge as a projection: g = 0.6517, g′ = 0.3574, angle 28.74°,
e = 0.3134. All nine fermion masses over the common scale v = 246.22 GeV give
pure numbers from 2.9×10⁻⁶ (electron) to 0.9919 ± 0.0017 (top, direct mass;
4.7σ from 1, and 0.93–0.94 in other mass definitions).

## Reading

Of the three guesses, the first is answered exactly (three numbers, no more),
the second describes units rather than physics, and the third finds one
relation that survives — Koide's — in the one place where the index counts
something. The two new measurements say more about the project than about the
constants: most of the corpus is dimensional analysis plus a rational number,
and the cross-domain structure that exists is invisible to a miner that
requires identical symbols.

## Caveats

- **Quark masses and electroweak inputs are an unverified copy** in mixed
  renormalisation schemes. The quark Koide values and the ladder tests show
  the shape of the test only. Lepton masses and all precision figures are
  from the CODATA file.
- **Every null model is a choice.** "Random" here means log-uniform over the
  observed span. A different prior changes the p-values, not the conclusions
  drawn at p ≈ 0.5.
- **The 10³ trials factor for Koide is an assumption**, stated as one. The
  single-formula figure is measured; the post-trial figure is an estimate.
- **Meter p-values are relative to its grammar**: no unary functions, at most
  four leaves, nulls drawn within ±20% of the target.
- **CODATA rows are not independent** (one constant in several units), so the
  Benford p-values flatter the fit.
- **Determinacy depends on how an equation is written** and on which symbols
  are declared constants; the corpus is hand-written and small.
- **The composite-parameter inputs other than α, G_F and the W/Z ratio are an
  unverified copy**, and the unification prediction is one-loop: higher orders
  move it by about one percent, so "−0.1%" means "consistent", not "exact".
- **Running is one-loop without thresholds**; the supersymmetric case is run
  from the Z mass for simplicity.

## What would change the conclusions

- A formula for a D4 parameter with a chance-calibrated p below 10⁻³ that
  fits inside the evidence budget — and then survives the next digit.
- A Belle II tau mass that moves away from 1776.97 MeV: that ends Koide.
- A larger corpus in which the share fixed by units drops well below 60%.
