# Iteration 150 plan (2026-12-07): the 2009 Higgs-mass prediction of asymptotic safety, scored at today's inputs

Follows [review 149](../review-149.md) section 1 (first step it opens). Committed before the run. Probe 189. Lead 43.

## What was read (arXiv 0912.0208 v2, ar5iv HTML, by a page-reading agent; equation numbers from ar5iv)

Shaposhnikov and Wetterich impose λ(k_tr) ≈ 0 and β_λ(k_tr) ≈ 0 at the transition scale k_tr = M_P / sqrt(2 ξ0) ≈ 1e19 GeV (eq. 2, 18; M_P = 2.4e18 GeV, ξ0 ≈ 0.024), for a positive gravitational anomalous dimension of λ (the case they call favoured). The prediction is m_H = m_min (eq. 22) with
m_min = 126.3 + 4.1 (m_t − 171.2)/2.1 − 1.5 (α_s − 0.1176)/0.002 GeV (eq. 12), theoretical uncertainty ± 2.2 GeV, two-loop running with one-loop matching, input m_t = 171.3 GeV (PDG 2008). m_min is the Higgs mass for which λ(k_tr) = 0. Their footnote 3: the prediction coincides with the multiple point principle of Froggatt and Nielsen. Written in December 2009; the Higgs boson was found in July 2012.

**This is not a new test.** With the top mass fixed at its measured value, λ(k_tr) = 0 is the condition of lead 43 (iterations 140 and 146) read for the Higgs mass instead of the top mass. What this step adds: the 2009 prediction scored as a sealed prediction, and its strain at today's precision stated in the Higgs-mass coordinate.

## Instrument

The three-loop instrument with the full matching of iteration 146 (`match146.py` functions, copied), running to k_tr = 1.0e19 GeV. Bisection in M_h for λ(k_tr) = 0 at fixed M_t, α_s, M_W.

## Gates and reading fixed in advance

- **SW-G0 (instrument)**: at their inputs (m_t 171.3, α_s 0.1176, M_W 80.384) the instrument gives M_h within 2.2 GeV (their stated uncertainty) of their 126.5 GeV.
- **Score of the 2009 prediction as written**: 126.3 + 4.1 × 0.1/2.1 = 126.5 ± 2.2 GeV against the measured 125.20 ± 0.11: within 2 σ → "came true at the stated precision".
- **Today**: M_h* = the instrument's M_h for λ(k_tr) = 0 at each of the three top-mass definitions of iteration 140 (A 172.57 ± 0.29 with scheme 0.5; B 172.52 ± 0.33 with scheme 0.5; C 172.4 ± 0.7), α_s 0.1180 ± 0.0009, M_W 80.3692 ± 0.0133. Uncertainty of M_h*: the top-mass error (experimental and scheme) and the non-perturbative 0.3 GeV carried through dM_h*/dM_t; α_s; matching (λ ± 0.0003, y_t ± 0.0005); M_W. T = |125.20 − M_h*| / sqrt(σ(M_h*)² + 0.11²). Reading as in iteration 140: T < 2 for at least one definition → alive; 2 ≤ T ≤ 5 for all → strained; T > 5 for all → rejected.
- Described: M_h* at k_tr = 1.22e19 GeV and at 2.4e18 GeV (the scale choice); eq. 12 itself evaluated at today's inputs.

## Limits known before

Not blind and not independent of lead 43. The condition β_λ ≈ 0 is not imposed separately (with the top mass fixed only one condition can be met; their m_min is defined by λ(k_tr) = 0). The gravitational running above k_tr is not modelled. One analyst.
