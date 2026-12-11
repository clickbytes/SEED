# Iteration 266 · analytic alignment-102 complement at fixed angles

Status: complete

The two alignments have disjoint effective masses **at the same splitting ratio, exact central angles and fixed normalization**. The closest of the four kinematic branch pairings still has a uniform mass separation greater than 0.04618019 meV across the original ratio interval. This pointwise comparison cancels a difference in fitted solar splittings. It does not imply the same separation if the two fits can use different ratios or angle values.

For alignment 102 the dimensionless Gram tau diagonal is \(2+20\epsilon^2+8\epsilon\cos\alpha\), while its trace is \(4+25\epsilon^2+8\epsilon\cos\alpha\). With \(S=5r_\nu/6+(1-r_\nu)T_3\) and \(\epsilon=\lambda_3\sqrt{r_\nu}/6\), their difference gives

\[
[(1+r_\nu)-S]\lambda_3=2+\frac{5r_\nu}{36}\lambda_3^2.
\]

The high root gives \(\epsilon\in[3.16477275,3.26015945]\) and \(\cos\alpha\in[-5.80975838,-5.64251340]\). It is kinematically impossible even before applying the 0.06–0.20 amplitude gate. The low root gives \(\epsilon\in[0.12269431,0.12639048]\). Its complex tau ratio is reconstructed from \(M_{\tau\tau}\) and \((HM)_{\tau\tau}\) as in 252, retaining both signs.

| Relative sign in 102 | Relative sign in 120 | Enclosure of 102 minus 120 (meV) |
|---|---|---:|
| Equal | Equal | [−0.604802311, −0.573142457] |
| Equal | Opposite | [−1.114978424, −1.091450262] |
| Opposite | Equal | [+0.046180199, +0.076990434] |
| Opposite | Opposite | [−0.463995913, −0.441317370] |

These are directed enclosures over 4,096 shared ratio cells. At rν=0.0308, the 102 candidates are 2.422663559 and 3.073016383 meV, versus 2.996365843 and 3.514685148 meV for 120. Four common ratios and both relative signs agree with the separate Takagi path. Conjugating both α and the raw Dirac phase leaves the masses invariant. The kinematic enclosures do not assert that every branch passes the charged-sector constraints.

Reproduce with `python experiments/2026-12-11-iter266/tau_102.py`. [Full output](../../experiments/2026-12-11-iter266/output-tau-102.txt).
