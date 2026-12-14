# FOUNDATION

> Programme scope: FOUNDATION is an optional boundary hypothesis in SEED; neither a universal axiom nor a generic consequence of an interacting UV fixed point. Its historical definition and sealed tests below are unchanged. See [UV handoff](uv-session-handoff.md).


The one page that says what FOUNDATION is, what follows from it, what does not, and what decides it. Other projects of the lab link here; their terms are in the [glossary](https://github.com/clickbytes/clickbytes/blob/main/GLOSSARY.md). Not a new result: every number is cited from the record that carries it.

## Definition

> **FOUNDATION** is the condition on the Higgs sector at the Planck scale: the Higgs quartic and its rate of change vanish there, λ_H(M_Pl) = 0 (**F1**) and β_λ(M_Pl) = 0 (**F2**), with M_Pl = 1.22 × 10¹⁹ GeV.

It is a postulate (O4 of [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY)), known from Froggatt and Nielsen (1995, for λ) and Shaposhnikov and Wetterich (2009). It is not derived here. λ_H is the Higgs quartic (V = λ_H|H|⁴, m_h² = 2λ_H v²); the seed parameter λ of [seed-function.md](seed-function.md) is a different object.

## The forms in use, and what depends on the end scale

Four forms of the condition are in use across the lab (added 2026-12-09, from the workspace note `physics/ALIGNMENT.md` of clickbytes/clickbytes; the end-scale comparison is exploratory, in `physics/JUNCTION.md` there):

| Form | Statement | Used by |
|---|---|---|
| F1 at an end point | λ_H(μ_end) = 0 | this page, SPECIAL-THEORY-OF-OBJECTIVITY, SEED rows E1 and E14 |
| F2 at an end point | β_λ(μ_end) = 0 | this page, SPECIAL-THEORY-OF-OBJECTIVITY L11 |
| tangency | min over μ of λ_H(μ) = 0: the quartic touches zero and does not cross it | DESSERT P14 and P15 (patches, not yet on `main`) |
| V2 with a resident | the same condition on the flattest direction λ̃_H = λ_H − λ_Hσ²/λ_σ of the potential of a Standard Model singlet σ | AVED (C-0006); AVED withdrew F1 as its own claim (C-0001) |

Moving the end point among M_Pl, M_Pl/√2 and M_Pl/√(8π) changes the critical top mass of F1 by only 0.03 GeV, but changes β_λ at the end point of F2 by a factor of about 1.9 (exploratory). So **F2 at an end point depends on a convention, and so does everything derived from it**, among them the two-resident result y_N = 0.27 and M_N = 4.5 × 10¹³ GeV of SPECIAL-THEORY-OF-OBJECTIVITY L11, which under tangency fixes no mass at all. Tangency does not depend on the end scale: where it touches zero is a property of the running (about 4.8 × 10¹⁷ GeV for the Standard Model at the critical top mass, exploratory). This page keeps the definition above, which is the one the sealed rows use.

## What follows from F1 in the Standard Model alone

| Quantity | Value | Record |
|---|---|---|
| critical top pole mass, three loops | 170.97 ± 0.48 GeV | row E1, iteration 146 |
| the same with the four-loop QCD term in the matching | 171.15 GeV | iteration 164 |
| critical short-distance mass | m_t(m_t) = 161.44 ± 0.29 GeV | row E14, iteration 164 |
| λ_H(M_Pl) at M_t 172.57 | −0.0103 | iteration 146 |
| distance of the measured Monte Carlo mass 172.57 ± 0.29 from E1 | T = 2.12 | row E1, iteration 155 statistic |

A second reading is DESSERT's study P7. With the 2026 PDG average of the Monte Carlo mass (172.60 ± 0.27) it reads the same gap as a positive transfer D ≈ +0.010 in λ_H, five budgets, 3.5 standard errors from zero (2.4 with an extra half GeV of doubt on the definition of the mass). The two statistics differ in what error they use; neither changes a sealed row.

## What does not follow

F2 is not met. In the Standard Model with F1 met by a lower top mass, β_λ(M_Pl) = +1.3 × 10⁻⁴ (SPECIAL-THEORY-OF-OBJECTIVITY, D3). With a resident that meets F1 at the measured top mass, DESSERT finds β_λ(M_Pl) = +7.0 × 10⁻⁵ at every mass of the resident, about seven standard errors above zero (P9, P10; the Standard Model's own value at that top mass is +16.7 × 10⁻⁵). The shift comes from λ going to zero, not from where the resident sits. So **F2 adds no condition on the resident's parameters, and F1 and F2 together predict no mass for one resident.** (With two residents, a singlet with a vacuum value and one seesaw neutrino, they fix y_N, and so M_N, but only if F2 is imposed at an end point: see the section above and SPECIAL-THEORY-OF-OBJECTIVITY L11. Under tangency they fix nothing: the same pair leaves a family, y_N from 0 to 0.27, and L11's 0.273 is its edge, where the touching point reaches M_Pl; at the reduced Planck mass the edge is 0.171, M_N 2.6 times lower. SPECIAL-THEORY-OF-OBJECTIVITY, the paragraph after L11 in `docs/theory-space.md`, computed 2026-12-09.) Whether F2 should be demanded at all is open (P9, "what this does not show").

## What it needs

An empty **desert**: nothing between the top quark and M_Pl that moves λ_H by more than the budget B = 0.0019. The top mass is the meter of the total transfer D. The measured mass sits above E1, so the meter reads positive: if FOUNDATION holds, the desert must supply about +0.010.

## Who can supply it (DESSERT, one resident at a time, λ_s = 0.1)

| Resident | Result | Study |
|---|---|---|
| singlet without a vacuum value, all of dark matter | at 702 GeV, λ_hS = 0.214; excluded by direct detection by a factor of about 21 | P4, P9 |
| singlet with a vacuum value | fills the meter at λ_hS ≈ 0.06 at any mass from 1 TeV to M_Pl; meets F1, not F2; predicts no mass | P3, P9 |
| heavy right-handed neutrinos | move the meter the wrong way, below zero | P3 |
| SMASH (Peccei–Quinn field, heavy neutrinos, axion) | a jump of 0.0112 to 0.0116 at m_ρ meets F1 for any m_ρ from 10⁸ GeV up to the Standard Model's instability scale of 4.0 × 10¹⁰ GeV; F2 adds nothing; the Peccei–Quinn scale, and with it the axion mass, stays free | P10; **the window is pending the instability scale**: at SMASH's inputs the DESSERT engine gives 1.48 × 10¹¹ GeV against 6.5 × 10¹² GeV printed by SMASH (AVED C-0011) |
| scalaron of R² inflation | a gradual upward push above about 3 × 10¹³ GeV, of a size nobody fixes | P11 |
| Higgs inflation | a step in λ four to fifteen times the whole budget, so the top-mass test is clean only if the step is small | P6 |

Reading: bosons fill the meter, fermions empty it. Several fillers fit and the data do not choose between them, the axion's among them. The meter says that a positive amount is needed, not what supplies it.

## What would decide it

A threshold scan of top pairs at an electron-positron collider (pole mass to about 0.1 GeV); α_s to ± 0.0001; the sealed rows that depend on the desert (E1, E2, E5, E13, E14) and those that do not (E3, E6 to E12, E15), scored by the rule DESSERT sealed before any measurement (P8). Until then FOUNDATION is neither confirmed nor refuted.

## Not shown

Whether SMASH or any other model is right; other values of λ_s; a strong phase transition; residents not in the table; the two-loop matching of the scalaron.
