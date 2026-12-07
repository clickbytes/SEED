# Iteration 156 (2026-12-07): S1, a joint prediction of the top mass and r? Closed by citation

Node S1 of [`plan-graph.md`](../plan-graph.md), from [review 156](../review-156.md) §9. Probe 195. Framework core, step 7: the literature answers the question, so there is no plan of a run and no script; this page holds the citations, their read level and the consequence. Report: [`iter-156-report.md`](iter-156-report.md).

## 1. The question

Does critical Higgs inflation (the Higgs as the inflaton, with λ and β_λ small near the Planck scale, the condition of leads 41 and 43) tie the tensor-to-scalar ratio r, or the tilt n_s, to the top pole mass M_t? If one rule fixed both future numbers, it would be one row (E12) charged once, and it would earn more bits than the separate rows E1 and E10 (iteration 155: the separate rows give at best +9.6 bits net, below the bar of 10).

## 2. What was read

Read level: an agent's reading of the arXiv HTML, full text, with section and equation numbers (framework core §4); 2102.04617 only partly verbatim (from §3.2 on, a summary). One reader.

| paper | what it says about M_t and r |
|---|---|
| Bezrukov and Shaposhnikov 2014, "Higgs inflation at the critical point", arXiv 1403.6078 (Phys. Lett. B 734, 249) | near the critical point the potential has three essential parameters (ξ, the Planck value λ₀, the coefficient b of the running; §3: "any values of n_s and r are now possible"). The masses enter through m_t* = m_t − C_t and M_h* = M_h − 3C_λ (eq. 16), where C_t and C_λ "cannot be fixed theoretically"; they are fitted from data (§4). Example: r = 0.12 with m_t* ≈ 169.8 GeV and ξ ≈ 8 (§4). Far from criticality the potential has one parameter and r is fixed (the large-ξ case, row E10) |
| Hamada, Kawai, Oda and Park 2014, "Higgs inflation still alive", arXiv 1403.5043 (Phys. Rev. Lett. 112, 241301) | parameters ξ, λ_min, μ_min (eq. 5); "the value of λ_min depends on the top quark mass, and we can set it arbitrarily small by tuning the top quark mass"; benchmark ξ = 7, r ≈ 0.2 |
| Hamada, Kawai, Oda and Park 2015, "Higgs inflation from Standard Model criticality", arXiv 1408.4864 (Phys. Rev. D 91, 053008) | "the Higgs potential is determined by three parameters, ξ, c and λ_min" (§V.1.2; c from μ_min = c M_P/√ξ, eq. 47); r from O(10⁻³) to 0.2 and n_s from 0.9 to 1.0; M_t only tunes λ_min (§II, §V.1.1); threshold corrections at the inflation scale (eq. 52) "cannot be determined unless we specify a UV theory"; with the one-loop Standard Model alone the minimum lies above the scale needed (§V.1.3) |
| Hamada 2015, "Standard Model criticality and Higgs inflation", arXiv 1504.04246 (proceedings; noted in review 156 as "the 2015 review", which it is not) | qualitative: λ and β_λ "become zero at string/Planck scale depending on the value of the top mass"; ξ = O(10) suffices at criticality; no r or n_s |
| Hamada, Kawai, Kawana, Oda and Yagyu 2021, arXiv 2102.04617 (a model with two singlets and right-handed neutrinos; noted as "the 2021 follow-up", unconfirmed) | r and n_s are functions of ξ and λ_SH at fixed M_t = 172.4 GeV (§5, summary level); no condition λ(M_Pl) = 0 is imposed |

## 3. Answer

**No.** No paper gives r or n_s as a function of M_t alone, and none predicts a pair (M_t, r).
- Near criticality, r is set mainly by ξ, which is free there (about 7 to 30), and by the distance to the critical point.
- M_t enters only as the knob that tunes that distance. Its value at the inflection point is shifted by matching or threshold constants that the papers fit or leave open.
- Far from criticality, r is fixed (about 0.003, row E10), but it does not depend on M_t.

So the condition of row E1 and the r of row E10 stay two separate rows, as iteration 155 scored them. **Row E12 is not sealed.**

## 4. Consequence

- S1 was the one step of review 156 that could raise the sealed envelope above the bar of 10 bits. It closes negative.
- With the rows sealed today and the precisions assumed in iteration 155, the most the envelope can earn is +9.6 bits net, below the bar. A finding would need a new sealed row from a mechanism, or measurements more precise than those assumed there. Rescoring known numbers cannot produce one (framework core §3).
- Lead 47 stays live through E9 and E10. The critical variant adds no prediction beyond them.

## 5. Limits

- Five papers by two groups, all written by proponents of the idea. The later literature on Palatini and other variants was not surveyed.
- 2102.04617 was read verbatim only up to §3.2.
- Not read and not used here: the claim, held from memory, that Higgs inflation needs the vacuum to stay stable up to the inflation scale. A reading of it would turn E1's direction into an inequality, not into a new row.
