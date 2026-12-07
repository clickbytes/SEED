# Iteration 164 report (2026-12-07): stated for the short-distance top mass, the condition λ(M_Pl) = 0 is 40% sharper; sealed as E14

- **Plan:** [`iter-164.md`](iter-164.md), committed before the run (9a8874c).
- **Script and output:** [`short_distance.py`](../../experiments/2026-12-07-iter164/short_distance.py) and [`output-short-distance.txt`](../../experiments/2026-12-07-iter164/output-short-distance.txt). The run took 23 s on the RTX 3070 Ti in float64.
- **Probe:** 203.

**Question.** Row E1 predicts the top **pole** mass at which λ(M_Pl) = 0: 170.97 ± 0.48 GeV. Part of that error, 0.3 GeV, comes from the definition of the pole mass, not from physics. The condition itself fixes a short-distance quantity, and a future threshold scan measures one. Stated for the MS-bar mass m_t(m_t), how sharp is it?

**Answer.**
- **m_t(m_t) = 161.44 ± 0.29 GeV** at λ(M_Pl) = 0 (M_h 125.20, α_s 0.1180, M_W 80.3692). E1's error, in the same units, is ± 0.46 GeV.
- All three gates passed:
  - **G0, engine:** λ(M_Pl) = −0.01436 at the reference point; M_crit = 170.972 GeV, as in iteration 146.
  - **G1, conversion:** m = 163.645 GeV, and α_s⁽⁶⁾ = 0.10885 (Marquard et al.: 163.643 and 0.1088).
  - **G2, four-loop shift:** +0.179 GeV, against +0.20 in Bednyakov et al.
- By the rule fixed in the plan, **row E14 is sealed**.

| source | pole mass (E1), GeV | m_t(m_t) (E14), GeV |
|---|---|---|
| λ(M_t) ± 0.0003 | 0.070 | 0.067 |
| y_t(M_t) ± 0.0005 | 0.087 | 0.083 |
| α_s ± 0.0009 | 0.363 | 0.260 |
| M_h ± 0.11 | 0.053 | 0.051 |
| M_W ± 0.0133 | 0.001 | 0.001 |
| measured-to-pole term (Buttazzo et al.) | 0.3 | — |
| four-loop truncation | (moves the value by +0.18) | 0.011 |
| **total** | **0.48** | **0.29** |

**Where the gain comes from.**
- **The 0.3 GeV term drops out.** It ties a measured Monte Carlo mass to the pole mass. The pole mass's own ambiguity is about 0.11 GeV (Beneke et al. 2016). Neither term enters a comparison of m_t(m_t) with m_t(m_t).
- **The α_s sensitivity falls from 0.36 to 0.26 GeV.** Part of the pole mass's α_s dependence sits in the conversion itself, and in the MS-bar statement it cancels.
- **The known four-loop QCD term barely moves E14.** It moves the pole-scheme value by +0.18 GeV, but m_t(m_t) by only 0.011 GeV. This is largely by construction, because the same series enters both steps. G2 is the independent check.

**Bits (the rule of iteration 155; described).**

| case | bits for the top | best case with 14 rows |
|---|---|---|
| E1 | 6.93 | 9.22 |
| E14 | 7.56 | 9.85 |
| E14 with α_s known to ± 0.0001 (a future collider; not in the plan, arithmetic on the budget) | 8.50 | **10.79** |

The last line is the first case in this project where the best case passes the 10-bit bar. It still needs the measurements to land on the centre. It needs a better α_s, not a faster computer.

**Today.** Nothing changes for the present tension. Today's measured top masses are Monte Carlo or pole masses, and converting them brings the 0.3 GeV term back. E1's T values (2.12 and 1.68) stand.
- An outcome line under E1 records the four-loop shift. With it, the pole-scheme value would be 171.15 GeV and T against the Monte Carlo average 1.9 (my arithmetic, the budget of iteration 146). E1 stays as sealed.
- The only direct m_t(m_t) read, 163.3 ± 2.7 GeV from the Tevatron cross-section (Alekhin, Djouadi and Moch 2012), is 0.7σ from E14.

**What changes.**
- Row E14 is sealed.
- W1 decides E1, E2, E5 and E14. E1 and E14 are one test, and the best case counts one of them.
- Lead 43 is annotated.
- The best case is +9.85 bits with 14 rows.

**Limits.**
- The conversion is QCD only. The three-loop QCD content of eq. 57 may differ from the coefficients of Marquard et al.; that residual sits inside the y_t ± 0.0005 term, which is kept.
- The α_s correlation between the prediction and a future measurement is not modelled.
- The condition is λ(M_Pl) = 0, not λ = β_λ = 0.
- The papers were read by agents. One analyst.
