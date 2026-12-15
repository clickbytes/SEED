# Asymptotic safety and the Higgs / top mass: extracts

Extraction rules used: text and equations copied from the arXiv PDFs (pdftotext, plus page renderings where symbols were lost). Page numbers are the printed page numbers (equal to PDF page numbers for these files). Equations marked "(reconstructed)" were rebuilt from a rendered page image; symbols are as printed. `NOT FOUND IN TEXT` = the paper does not state it.

Sources:
- **Paper A**: M. Shaposhnikov, C. Wetterich, "Asymptotic safety of gravity and the Higgs boson mass", arXiv:0912.0208v2 (8 pp.).
- **Paper B1**: A. Eichhorn, A. Held, J. M. Pawlowski, "Quantum-gravity effects on a Higgs-Yukawa model", arXiv:1604.02041v2 (toy model, no mass prediction).
- **Paper B2**: A. Eichhorn, A. Held, "Top mass from asymptotic safety", arXiv:1707.01107v3 (6 pp.).

---

## Paper A (arXiv:0912.0208)

### A1. Gravity-induced anomalous dimensions and fixed-point conditions

Gravity contribution to the running (p.2, eq. 3-4):
> "β_j^grav = (a_j / 8π) (k² / M_p²(k)) x_j ." (3)
> "A_j = a_j / (16π ξ0)." (4)
> "x_j(k) ∼ k^{A_j} ." (5)

Scale dependence of the Planck mass (p.1, eq. 1; p.2, eq. 2):
> "M_P²(k) = M_P² + 2ξ0 k² ," (1)
> "k_tr = M_P / (√(2ξ0)) ≈ 10^19 GeV." (2)

Which couplings are set to zero at the Planck scale (p.3):
> "h²_UV = 0, while λ has an infrared fixed point λ_IR = 0 in the limit where h and g_i vanish for k ≫ k_tr. This setting is realized for a_h < 0, a_λ > 0."

> "We emphasize that only inequalities for a_h and a_λ are needed for this prediction, while the precise value of these constants does not matter. It is also essential that the sign of the gravity contribution to the running of all gauge couplings is negative, a_i < 0."

Gauge sector (p.3, eq. 10):
> "Assume for simplicity that a_1 = a_2 = a_3 = a_g ..."
> "g²_{1,UV} = 0 , g²_{1,IR} = 6π|a_g| / (41ξ0) ," (10)
> "We will assume in the following a_g < a_g^crit and take for definiteness the value |a_g| ∼ 1." with "a_g^crit ≈ −0.013" (p.3). "g_2 and g_3 cannot be predicted." (p.3)

Top Yukawa (p.3-4, eq. 11):
> "h²_UV = 0 , h²_IR = 2π|a_h| / (9ξ0)" (11)
> "For the interesting case a_h < 0 ..." "a realistic setting requires a_h < a_h^crit ≈ −0.005." (p.3-4)
> "a realistic value requires a_h = a_h^crit, h_IR ≈ 0.38." (p.4)
> "For a_h > 0 ... This would predict h²(k_tr) = 0, and therefore a vanishing top quark mass. Clearly, this case is rejected by experiment." (p.3)

Quartic coupling, the central condition (p.4-5):
> "λ(k_tr) ≈ 0 , β_λ(k_tr) ≈ 0 ." (18)
> "This suggests that the fundamental theory may be characterized by a fixed point at λ = 0 also for nonzero h and g, thereby predicting m_t to be close to 170 GeV." (p.5)
> "a_g ≤ a_h ≤ a_h^crit ." (19)  (required so that the Yukawa term dominates the gauge terms in β_λ at large k; p.5)

Gravity-induced anomalous dimension of λ, values quoted (p.4, eq. 14):
> "a_λ ≈ 3.1 , A_λ ≃ 2.6 ." (14)
> "the evidence that this is indeed the case for the SM coupled to gravity comes from computations of [11, 12]" (p.4)

Infrared fixed point for negative A_λ (p.6, eq. 23):
> "λ_IR = π|a_λ| / (24ξ0) = (2π²/3) |A_λ| ." (23)

Simplified β_λ in the high-energy regime (p.5, eq. 20):
> "β_λ = (a_λ / 16πξ0) λ + (1/16π²)(24λ² + 12λh² − 6h⁴) ." (20)

Fixed-point condition for λ when a_h = a_h^crit (p.5, eq. 21):
> "24λ*² + 12λ* h*² − 6h*⁴ + (π a_λ λ*) / ξ0 = 0 ." (21)

Boundary trajectory for λ (p.4, eq. 15-16; eq. 15 reconstructed):
> "λ(k) = − ∫_k^∞ (dk′/k′) ( (1 + 2ξ0 k²/M_P²) / (1 + 2ξ0 k′²/M_P²) )^{a_λ / (32π ξ0)} × β_λ^SM(x_j(k′))" (15, reconstructed)
> "λ(k_tr) = −C β_λ^SM(h(k_tr), g_i(k_tr)) ," where "C is positive and of order one." (16)

Stated domain of the anomalous dimensions (p.3-4):
> "For a_g < 0 all gauge couplings are asymptotically free." (p.3)
> "ag ≤ ah ≤ acrit_h" and "for a_g < 0, a_g ≤ a_h ≤ a_h^crit, a_λ > 0 we find that indeed only a single value of λ(k_F) can be extrapolated to arbitrarily large k" (p.5)

### A2. Predicted Higgs mass and uncertainty budget

Prediction, abstract (p.1):
> "For a positive gravity induced anomalous dimension A_λ > 0 the running of the quartic scalar self interaction λ at scales beyond the Planck mass is determined by a fixed point at zero. This results in m_H = m_min = 126 GeV, with only a few GeV uncertainty. This prediction is independent of the details of the short distance running and holds for a wide class of extensions of the SM as well. For A_λ < 0 one finds m_H in the interval m_min < m_H < m_max ≃ 174 GeV ..."

Central relation (p.5, eq. 22):
> "m_H = m_min ." (22)

Lower and upper bounds (p.4, eq. 12-13; printed verbatim):
> "m_min = [126.3 + ((m_t − 171.2)/2.1) × 4.1 − ((α_s − 0.1176)/0.002) × 1.5] GeV ," (12)
> "m_max = [173.5 + ((m_t − 171.2)/2.1) × 0.6 − ((α_s − 0.118)/0.002) × 0.1] GeV ," (13)
> "where α_s is the strong coupling at the Z-mass, with theoretical uncertainty in m_min equal to ±2.2 GeV. These numbers are taken from the recent two-loop analysis of [40] ... The value of m_max corresponds to the (somewhat arbitrary) criterion λ(k_tr) < 6, but changes only very little for arbitrarily large λ(k_tr)." (p.4)

Inputs and their numbers:
- m_t: central value "m_t = 171.3 GeV [34]" (p.4, PDG 2008); eq. 12-13 use 171.2 as reference (as printed).
- α_s: reference 0.1176 in eq. (12) and 0.118 in eq. (13), error scale 0.002 in both.
- Theory error: "±2.2 GeV" on m_min (p.4). "the theoretical error can go down from 2.2 GeV to 0.4 GeV if one upgrades the one-loop pole matching at the electroweak scale and two loop running up to the Planck scale to the two-loop matching and 3-loop running" (p.5-6). Also "3-loop beta-functions for the SM are not known by now, and ... the two-loop pole matching has never been carried out." (p.6)
- Numerics (p.5, footnote text): "in the numerical computations we used for β_j^SM the two-loop RG equations and one-loop pole matching of the physical parameters".

Effect of a_h at its critical value (p.5):
> "The value of m_H can only increase if the top Yukawa coupling is close to its non-Gaussian fixed point, h_IR, realized for a_h = a_h^crit, which leads to the existence of the non-trivial fixed point in λ (21). Taking, as an example, a_g = −1, a_h^crit ≃ −0.005, one gets from (21) λ* = 0.043. This shifts up the prediction of the Higgs mass by not more than 8 GeV. Taking smaller |a_g| decreases this shift."

Worked numbers (p.5):
> "for a_g = −1, a_h = −0.5, and a_λ = 3 the admitted RG trajectories exist for a large variety of top masses: m_t = 171.3 GeV leads to m_H ≃ 126.5 GeV, whereas m_t = 230 GeV requires m_H ≃ 233 GeV."

Insensitivity claim (p.5):
> "As expected, the prediction is quite insensitive to the specific values of a_g, a_h and a_λ and reads m_H = m_min."

LHC testability and precision (p.5):
> "The prediction (22) can be tested at the LHC. Given the fact that the accuracy in the Higgs mass measurements at the LHC can reach 200 MeV, the reduction of theoretical uncertainty and of experimental errors in the determination of the top quark mass and of the strong coupling constant are highly desirable."

Caveat on the lower bound (p.4): "The admitted region contains also very small top and Higgs masses, excluded experimentally."

### A3. Standard Model RG equations used and boundary conditions

Low-energy running (p.2, one-loop, eq. 2 as printed):
> "k ∂x_j/∂k = β_j^SM , with one loop expressions"
> "β_1^SM = 41/(96π²) g_1³ , β_2^SM = −19/(96π²) g_2³ ," (p.2)

p.3 (one-loop, eq. 6-8; printed):
> "β_3^SM = −7/(16π²) g_3³ ," (6)
> "β_h^SM = (1/16π²) [ (9/2) h³ − 8g_3² h − (9/4) g_2² h − (17/12) g_1² h ] ," (7)
> "β_λ^SM = (1/16π²) [ 24λ² + 12λh² − 9λ(g_2² + (1/3) g_1²) − 6h⁴ + (9/8) g_2⁴ + (3/8) g_1⁴ + (3/4) g_2² g_1² ] ." (8)

Full flow (p.3, eq. 9):
> "k dx_j/dk = β_j^SM + β_j^grav ." (9)

Boundary conditions:
- Gauge couplings fixed to experimental values at low energy: "As for the gauge couplings, we will fix their values at small energies to the experimental ones, but will leave λ and h undetermined for the time being." (p.3)
- Starting point: "numerical computations ... starting at the Fermi scale k_F with the gauge couplings as inferred from experiment and with a given fixed m_t" (p.5).
- Regularity: "λ(k) remains positive for all values of k" (p.5); "For k ≫ k_tr the gauge couplings can be neglected for the running of h and λ." (p.3)
- Higher loops: the paper uses one-loop β-functions (eq. 6-8, labelled "one loop" on p.2) for the analytic argument; numerics use two-loop β-functions and one-loop pole matching (p.5). Three-loop SM running is not used (p.6).

### A4. Free (not fixed) gravity parameters

The text does not state a count. Every gravity-side quantity that appears without a numerical fixed value:
1. **ξ0**: "ξ0 ≈ 0.024 from a numerical solution of FRGE [5, 11, 12]" (p.2); "the exact value of which is not essential for our considerations" (p.1-2).
2. **a_g** (common gauge anomalous-dimension coefficient): "|a_g| ∼ 1" taken as an example; constraint "a_g < a_g^crit ≈ −0.013" (p.3).
3. **a_h** (Yukawa): constraint "a_h < a_h^crit ≈ −0.005" (p.3-4); "a_h = a_h^crit, h_IR ≈ 0.38" (p.4); "The precise value of these constants does not matter" (p.3); "At present, the value of a_h is not known reliably." (p.4)
4. **a_λ**: "a_λ > 0" required; example "a_λ ≈ 3.1" from [11, 12] (eq. 14, p.4); example "a_λ = 3" (p.5).
5. **A_μ** (mass-parameter anomalous dimension, sets the μ² sector only): "From presently published results [11, 12] for the scalar theory coupled to gravity one infers A_μ = 1.83; what happens in the full SM is unknown." (p.6)
6. **C** in eq. (16): "C is positive and of order one" (p.4), not fixed.
7. Not a free gravity parameter but used: M_P = "2.4 × 10^18 GeV" (p.1), low-energy Planck mass.

My count, not the paper's: 4 gravity inputs for the Higgs sector (ξ0, a_g, a_h, a_λ), plus A_μ for the mass parameter (5 total). The paper's claim is that m_H = m_min holds for A_λ > 0 for any admissible values of a_g, a_h, a_λ (p.1, p.5).

### A5. Conclusions about the top mass, and testability

Top-mass bound (p.5, eq. 17):
> "m_t ≥ m_t^min ," (17)
> "where m_t^min ≃ 170 GeV, slightly depending on the values of anomalous dimensions (for example, a_g = a_h = −1, a_λ = 3 gives m_t^min ≃ 173.4 GeV, whereas a_g = −1, a_h = −0.5, a_λ = 3 leads to m_t^min ≃ 169.3 GeV). It is interesting that the experimental value m_t = 171.3 GeV is very close to this lower limit." (p.5)

Top-mass prediction statement (p.5): "This suggests that the fundamental theory may be characterized by a fixed point at λ = 0 also for nonzero h and g, thereby predicting m_t to be close to 170 GeV."

Falsification and tests, as written:
- Higgs mass: "The prediction (22) can be tested at the LHC." (p.5)
- Conclusion (p.7): "Detecting the Higgs scalar with mass around 126 GeV at the LHC could give a strong hint for the absence of new physics influencing the running of the SM couplings between the Fermi and Planck/unification scales."
- Top mass: a_h > 0 gives "a vanishing top quark mass. Clearly, this case is rejected by experiment." (p.3)
- Explicit falsification criterion, e.g. a stated m_H or m_t value that would exclude the scenario: NOT FOUND IN TEXT.
- The alternative A_λ < 0 scenario: "mH to be in the IR-interval mmin < mH < mmax, with mmin and mmax given by eqs. (12,13)" (p.6). No numerical exclusion is stated.

Caveats the paper itself states (p.6): "Clearly, computations of signs and magnitudes of gravitational anomalous dimensions A_i are needed to remove yet another source of uncertainties." and "The prediction m_H ≈ m_min does not only hold for the hypothesis that the SM plus gravity describes all the physics relevant for the running of couplings. It generalizes to many extensions of the SM and gravity..."

---

## Paper B1 (arXiv:1604.02041): Higgs-Yukawa toy model

- No top-mass or Higgs-mass prediction. Stated scope (PDF p.1): "we focus on a toy model of the Yukawa sector of the Standard Model, a matter system with a massless Dirac fermion and a real scalar interacting via a Yukawa term with coupling y, in the presence of quantum gravity."
- Conjecture cited, not computed (PDF p.1): "In this spirit it has been conjectured that the Higgs mass could be predicted within asymptotic safety [70, 71]."
- Caveat on the top Yukawa (PDF p.7): "The top-Yukawa coupling in the Standard Model is of the order y ≈ 0.4/√2 at the Planck scale. This might suggest that the fixed point that we have analyzed here is not one which is compatible with the properties of the Standard Model at low energies."
- Free gravity parameters for a Higgs/top prediction: NOT FOUND IN TEXT (text lists "the graviton mass parameter µh ... constitute free parameters of our equations", a toy-model statement, not a SM prediction).

---

## Paper B2 (arXiv:1707.01107): Top mass from asymptotic safety

### B2-1. Headline predictions and their stated uncertainties

Abstract (p.1):
> "We discover that asymptotically safe quantum gravity could predict the top-quark mass. ... We find that in a part of this range, a difference of the top and bottom mass of approximately 170 GeV is generated and the Higgs mass is determined in terms of the top mass. ... and yield a top pole mass of M_t,pole ≈ 171 GeV."

Stated numbers:
- **M_t,pole ≈ 171 GeV** (p.4): "we obtain an estimate of the top pole mass of M_t,pole = 171, falling in the vicinity of the experimentally determined value [30]." Conclusion (p.5): "specifically yields a top pole mass M_t,pole ≈ 171 GeV."
- Running top mass **M_t = 161 GeV** on the predictive trajectory (p.4), before the running-to-pole correction.
- Higgs mass **M_h = 132 GeV** in the truncation (p.4): "yielding a Higgs mass of M_h = 132 GeV in our simple truncation."
- With right-handed neutrinos (and axion) included in the gravitational couplings (p.5): "we obtain a running top mass of M_t = 182 (185) GeV."
- Bottom-top relation (p.3): "Specifically, M_t,pole − M_b ≥ 160 GeV holds for M_b ≲ 11 GeV." Input "M_b = 4.18 GeV" (p.3).
- Uncertainty: "changes of up to 60% in the fixed-point values" (p.4); "In Fig. 3 we include an ellipse with 60% overall spread, resulting in a rather significant variation for M_t." and "the larger ellipse with a radial deviation of 60%" (p.4). A numerical error bar on M_t: NOT FOUND IN TEXT (only the Fig. 3 band). The QCD running-to-pole correction is "not included in the values shown in Fig. 3" (p.4).
- Caveat (p.5): "The predicted values of the masses depend on the microscopic values of the gravity couplings, which are only known in approximations."

### B2-2. Free gravity parameters

- Truncation: "we truncate the microscopic gravitational dynamics to an Einstein-Hilbert action parameterized by a dimensionless running Newton coupling G_N = Ḡ_N k² and dimensionless running cosmological constant Λ = Λ̄ k^{-2}." (p.2)
- Fixed point values used (p.3, eq. 9): "G*_N = 3.29 , Λ* = −4.51 ." (9), derived from the gravity beta functions (eq. 7-8).
- Constraint on the region (p.2 and p.5): "To reach the observationally viable regime in our parameterization Λ* ≲ −3.3 has to hold." (p.2)
- Count: 2 gravitational parameters (G_N, Λ), of which the paper's central result uses the specific values (9). The count is my summary; the paper does not state one.
- SM side: "the top Yukawa is no longer a free parameter of the model" (p.3); "two of the free parameters of the SM" are eliminated (p.1). The paper also states the SM "contains 19 free parameters" (p.1).

### B2-3. Fixed-point structure and RG equations (verbatim)

Top Yukawa and quartic beta functions (p.2, eq. 1-2, as printed):
> "β_yt = (1/32π²) ( 9y_t³ + 3y_b² y_t + y_t (−16g_3² − (9/2) g_2² − (17/10) g_1²) ) + G_N y_t f_y(Λ) ," (1)
> "β_λ4 = (1/8π²) ( 12λ_4² + 6λ_4 (y_t² + y_b² − (3/20) g_1² − (3/4) g_2²) − 3(y_t⁴ + y_b⁴) + (27/400) g_1⁴ + (9/16) g_2⁴ + (9/40) g_1² g_2² ) + G_N λ_4 f_λ4(Λ) ," (2)
> "f_y(Λ) = (96 + Λ(−235 + Λ(103 + 56Λ))) / (12π (3 + 2Λ(−5 + 4Λ))²) ," (3)
> "f_λ4(Λ) = (165 − 8Λ(61 + Λ(−49 + 4Λ))) / (6π (3 + 2Λ(−5 + 4Λ))²) ." (4)

Gauge couplings (p.2, eq. 5):
> "β_g1 = (g_1³/16π²)(41/10) − G_N g_1 f_g(λ) ," (5, the g-argument printed as λ in the source; likely a typo for Λ, as printed)
> "β_g2 = −(g_2³/16π²)(19/6) − G_N g_2 f_g(Λ) ," "β_g3 = −(g_3³/16π²) 7 − G_N g_3 f_g(Λ), f_g(Λ) = 5(1 − 4Λ) / (18π(1 − 2Λ)²) ."

Fixed point (p.2, eq. 6, reconstructed from rendered page):
> "y_t* = √(32π/3) · √(−G_N f_y(Λ)) , y_b* = 0 , g_i* = 0 ." (6)
> "We focus on the fixed point which features a higher predictive power due to the irrelevance of the quartic Higgs coupling" (p.2)

Gravity beta functions (p.3, eq. 7-8):
> "β_GN = 2 G_N − G_N² f_GN(Λ) ," (7, first line)
> "β_Λ = −2Λ − (G_N/2π)(7 − 3/(2(3 − 4Λ)) + N_W − N_S/2 − N_V − 5/(2(1 − 2Λ)) − 8 ln(3/2)) − G_N Λ f_GN(Λ) ," (7, second line)
> "with N_S scalars, N_V gauge fields and N_W Weyl fermions (N_S = 4, N_V = 12, N_W = 45 for the SM)" (p.3)

Bottom/top relation (p.3, eq. 10):
> "ỹ = y_b − (1/5) y_t ," (10)

Upper bound (p.3): "Asymptotically safe quantum gravity with microscopic values according to Eq. (9) enforces upper bounds on the top- and bottom-quark mass ... The basin is limited by interacting fixed points, cf. Eq. (6)."

Fixed-point values in the RG flow (p.4, eq. 11):
> "y_b* = 0 , y_t* = 0.36 , λ_4* = 0.01 , g_i* = 0 ," (11)

### B2-4. Conclusions and testability (verbatim)

- "The top mass and Higgs mass arise as predictions in this setting. In particular, fixing the bottom mass to its observed value enforces a mass difference between top and bottom of approximately 170 GeV." (p.5)
- "We discover an upper bound on the top mass: It is set by a quantum-gravity induced interacting fixed point for the top Yukawa." (p.5)
- Stability/Higgs caveat (p.2): "The positive value of λ_4 at and beyond the Planck scale leads to an overestimation of the Higgs mass in the IR, as the experimentally determined value of the Higgs mass appears to lie slightly below the stability bound"
- Exclusion region (p.2): "if the microscopic value of the cosmological constant ... falls into the region Λ* ≳ −3.3, then the top and bottom Yukawa only feature a free fixed point at which they are irrelevant. Thus, they remain stuck at zero in the transplanckian regime down to M_Planck, implying a vanishing top and bottom mass at the electroweak scale."
- Caveat (p.5): "We caution that the full system might feature fixed-point values in the regime Λ* > −3.3. Quantitatively precise results require extensions of the truncation in the gravity sector, and a matching at the Planck scale to the NNLO running of the SM."
- Explicit observational falsification criterion: NOT FOUND IN TEXT.

---

## Cross-paper notes (for comparison only)

- A predicts m_H = 126 GeV (theory ±2.2 GeV, abstract "a few GeV") from a fixed point λ = 0 with inputs m_t, α_s and free a_g, a_h, a_λ. B2 predicts M_t,pole ≈ 171 GeV and M_h = 132 GeV in a different (FRG, Einstein-Hilbert truncation) setting with 2 gravitational parameters and a 60% systematic band with no numerical error bar on M_t.
- A's m_t bound (eq. 17, m_t ≥ ~170 GeV) and B2's "upper bound on the top mass" are different statements: A bounds from below, B2 bounds from above (p.3, p.5 of B2).
