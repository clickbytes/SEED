# Litim & Sannino, "Asymptotic safety guaranteed", arXiv:1406.2337v2 (JHEP 2014)

Equations transcribed from the paper's rendered pages (not from memory). Equation numbers and printed page numbers match the paper; page numbers = PDF page numbers.

Naming note: the paper does not use the symbol alpha_u. The single-trace scalar quartic is u (Lagrangian eq. (13)), and its rescaled coupling is written alpha_h (eq. (15)). Likewise the double-trace coupling v is alpha_v. Where the request says alpha_u / beta_u, the paper's symbol is alpha_h / beta_h.

---

## (1) Definitions: epsilon and rescaled couplings

Gauge-Yukawa Lagrangian, eqs. (9)-(14), p. 9:

    L = L_YM + L_F + L_Y + L_H + L_U + L_V
    L_U = −u Tr (H† H)^2        (13)
    L_V = −v (Tr H† H)^2        (14)

Rescaled couplings, eq. (15), p. 9:

    alpha_g = g^2 N_C / (4π)^2 ,   alpha_y = y^2 N_C / (4π)^2 ,   alpha_h = u N_F / (4π)^2 ,   alpha_v = v N_F^2 / (4π)^2 .        (15)

Paper's text after (15): "We also use the shorthand notation beta_i ≡ ∂_t alpha_i with i = (g, y, h, v) to indicate the β-functions for the couplings (15)."

epsilon, eq. (19), p. 10 (text on p. 10 links it to B):

    B = -(4/3) ε ,   where   ε = N_F / N_C − 11/2 .        (19)

    0 ≤ ε ≪ 1 .        (20)

Note: this ε is NOT a dimensional-regularisation epsilon. The paper works strictly in D = 4 (text, p. 10: "Note that a linear term A alpha_g is absent ... as we strictly stick to four dimensions"). The Veneziano limit keeps N_F/N_C fixed and makes ε continuous.

---

## (2) Beta functions

### Leading order (gauge only, one loop), eq. (16), p. 9

    beta_g = ∂_t alpha_g = −B alpha_g^2 .        (16)

### NLO (two-loop gauge, no Yukawa), eq. (21), p. 10

    ∂_t alpha_g = −B alpha_g^2 + C alpha_g^3 .        (21)

Paper's text (p. 10): "However, in the absence of Yukawa interactions one finds C = 25 [97] to leading order in ε."

### NLO, gauge + Yukawa (one-loop Yukawa), eq. (23), p. 11

    beta_g = alpha_g^2 { (4/3) ε + (25 + (26/3) ε) alpha_g − 2 (11/2 + ε)^2 alpha_y } ,
    beta_y = alpha_y { (13 + 2ε) alpha_y − 6 alpha_g } .        (23)

### Quartic (one-loop, scalar sector), eqs. (32)-(33), p. 13

    beta_h = −(11 + 2ε) alpha_y^2 + 4 alpha_h (alpha_y + 2 alpha_h) ,        (32)
    beta_v = 12 alpha_h^2 + 4 alpha_v (alpha_v + 4 alpha_h + alpha_y) .        (33)

Paper's text (p. 13): "The one-loop running of the quartic couplings given by" (32), (33).

beta_u: NOT FOUND IN TEXT as a separate symbol. The paper's beta for the single-trace quartic (u, rescaled alpha_h) is eq. (32) above.

### Higher-order corrections (NNLO), eq. (34), p. 14

    Δbeta_y^(2) = alpha_y { (20ε − 93)/6 alpha_g^2 + (49 + 8ε) alpha_g alpha_y − ( 385/8 + (23/2) ε + (ε^2)/2 ) alpha_y^2 − (44 + 8ε) alpha_y alpha_h + 4 alpha_h^2 } ,

    Δbeta_g^(3) = alpha_g^2 { ( 701/6 + (53/3) ε − (112/27) ε^2 ) alpha_g^2 − (27/8) (11 + 2ε)^2 alpha_g alpha_y + (1/4) (11 + 2ε)^2 (20 + 3ε) alpha_y^2 } .        (34)

Paper's text (p. 14): "For consistency, we also include the two-loop corrections to the running of the Yukawa coupling and the three-loop contributions to the running of the gauge coupling". The full NNLO system is beta_g + Δbeta_g^(3), beta_y + Δbeta_y^(2), beta_h, beta_v (the paper's "NNLO" system; eq. (34) is added to (23)/(32)).

### Other beta functions in the text (not for these couplings, for completeness)

Section V, eqs. (71)-(73), pp. 27-28, pure gauge at large N_F, in the variable x = 4 N_F T_R alpha (not alpha_g):

    (3/(2x)) β(x)/x = 1 + H(x)/N_F + O(N_F^−2) .        (71)

    α* = 3/(2 N_F) − (1/(2 N_F)) exp( −a · N_F/N_C + b(N_C) ) ,  where a = 8 and b(N_C) ≃ 15.857 + 2.632/N_C^2 .        (72)

    ϑ = −(3/4)(N_C/N_F) exp( a · N_F/N_C − b(N_C) ) .        (73)

These are the large-N_F all-order results. They are stated by the paper as a separate framework from eqs. (23)/(32)/(33)/(34).

---

## (3) Fixed-point values and exponents

### Gaussian fixed point, eq. (24), p. 11

    (alpha_g*, alpha_h*) = (0, 0) .        (24)

### UV fixed point (gauge-Yukawa, NLO), eqs. (25)-(26), p. 11

    alpha_g* = (26ε + 4ε^2)/(57 − 46ε − 8ε^2) = 26/57 ε + 1424/3249 ε^2 + 77360/185193 ε^3 + O(ε^4) ,
    alpha_y* = 12ε/(57 − 46ε − 8ε^2) = 4/19 ε + 184/1083 ε^2 + 10288/61731 ε^3 + O(ε^4) .        (25)

    alpha_g* = 0.4561 ε + 0.4383 ε^2 + 0.4177 ε^3 + O(ε^4)
    alpha_y* = 0.2105 ε + 0.1699 ε^2 + 0.1667 ε^3 + O(ε^4)        (26)

IR fixed point, eq. (27), p. 12 (the paper: "For ε > 0 this fixed point cannot be reached ..."):

    (alpha_g*, alpha_y*) = ( −4ε/(75 + 26ε), 0 ) .        (27)

### Scalar fixed points (NNLO, gauge-Yukawa-scalar), eqs. (36)-(38), pp. 14-15

    alpha_h1,h2* = (±√23 − 1) ε/19 + O(ε^2) ,        (36)
    (paper: alpha_h2* < 0 < alpha_h1*; "the fixed point alpha_h* ≡ alpha_h1* > 0 is the sole value ...")

    alpha_g* = 26/57 ε + 23(75245 − 13068 √23)/370386 ε^2 + O(ε^3)
    alpha_y* = 4/19 ε + ( 43549/20577 − 2300√23/6859 ) ε^2 + O(ε^3)
    alpha_h* = (√23 − 1)/19 ε + ( 1168991 − 202249√23 )/(82308√23) ε^2 + O(ε^3) .        (37)

    alpha_g* = 0.4561 ε + 0.7808 ε^2 + 3.112 ε^3 + O(ε^4)
    alpha_y* = 0.2105 ε + 0.5082 ε^2 + 2.100 ε^3 + O(ε^4)
    alpha_h* = 0.1998 ε + 0.5042 ε^2 + 2.045 ε^3 + O(ε^4) .        (38)

    ε ≤ ε_max = 0.117 ...        (39)

### Double-trace fixed points, eq. (42), p. 15 (numerical values on p. 16)

    alpha_v1,v2* = −(1/19) ( 2√23 ∓ √(20 + 6√23) ) ε + O(ε^2) .        (42)

    Numerically (p. 16): alpha_v1* = −0.1373 ε and alpha_v2* = −0.8723 ε, up to quadratic corrections in ε.

### Eigenvalues (universal scaling exponents)

NLO gauge-Yukawa, eq. (29), p. 12:

    ϑ1 = −(104/171) ε^2 + (2296/3249) ε^3 + (1387768/1666737) ε^4 + O(ε^4) ,
    ϑ2 = (52/19) ε + (9140/1083) ε^2 + (2518432/185193) ε^3 + O(ε^4) .        (29)

    ϑ1 = −0.608 ε^2 + 0.707 ε^3 − 0.833 ε^4 + O(ε^5) ,
    ϑ2 = 2.737 ε + 8.44 ε^2 + 13.599 ε^3 + O(ε^4) .        (30)

NNLO gauge-Yukawa-scalar, eq. (40), p. 15:

    ϑ1 = −(104/171) ε^2 + (2296/3249) ε^3 + (4531558295989 − 922557832416√23)/46931980446 ε^4 + O(ε^5) ,
    ϑ2 = (52/19) ε + (136601719 − 22783308√23)/4094823 ε^2 + O(ε^3) ,
    ϑ3 = (16√23)/19 ε + 4 (217933589√23 − 695493228)/94180929 ε^2 + O(ε^3) .        (40)

    ϑ1 = −0.608 ε^2 + 0.707 ε^3 + 2.283 ε^4 + ... ,
    ϑ2 = 2.737 ε + 6.676 ε^2 + ... ,
    ϑ3 = 4.039 ε + 14.851 ε^2 + ... .        (41)

Scalar double-trace eigenvalue, eq. (44), p. 16:

    ϑ4 = (8ε/19) √(20 + 6√23) + O(ε^2) .        (44)
    (paper: "Numerically, ϑ4 = 2.941 ε + O(ε^2).")

Leading-order summary, eq. (46), p. 17:

    ϑ1 = −0.608 ε^2 + O(ε^3)
    ϑ2 = 2.737 ε + O(ε^2)
    ϑ3 = 4.039 ε + O(ε^2)
    ϑ4 = 2.941 ε + O(ε^2) .        (46)

Gap, eq. (67), p. 25: Δ = (52/19) ε + O(ε^2) .

---

## (4) Number of UV-relevant / irrelevant directions

Verbatim statements from the paper:

- p. 13 (NLO, gauge-Yukawa): "Firstly, the gauge-Yukawa system at NLO has developed a relevant and an irrelevant eigendirection with eigenvalues ϑ1 < 0 and ϑ2 > 0, respectively." (Footnote 3: "Strictly speaking, there are two further marginal eigenvalues ϑ3,4 = 0 related to the scalar selfinteractions which we have taken as classical.")

- p. 17, eq. (47) (FP1, NNLO, both scalar invariants perturbatively irrelevant):
      ϑ1 < 0 < ϑ2 < ϑ4 < ϑ3 .        (47)
  "At FP1, both scalar invariants are perturbatively irrelevant and the eigenvalue spectrum is" (47).

- p. 17, eq. (48) (FP2):
      −ϑ4 < ϑ1 < 0 < ϑ2 < ϑ3 .        (48)

- p. 17, eq. (49) (FP3, gauge-Yukawa-scalar subsystem):
      −ϑ3 < ϑ1 < 0 < ϑ2 .        (49)

- p. 18, Table I (number of relevant/irrelevant eigenvalues):
      FP1: relevant ϑ1; irrelevant ϑ2, ϑ3, ϑ4
      FP2: relevant −ϑ4, ϑ1; irrelevant ϑ2, ϑ3
      FP3: relevant −ϑ3, ϑ1; irrelevant ϑ2

- p. 24 (Sec. IV D, operator ordering): "The eigenvalue ϑ1 is dominated by the gauge and ϑ2 dominated by the Yukawa coupling."

- p. 19 (Sec. III G, phase diagram): "The UV fixed point has a relevant and an irrelevant direction, corresponding to the two thick red trajectories one of which is flowing out of and the other into the UV fixed point."

Summary: the NLO gauge-Yukawa UV fixed point has 1 relevant and 1 irrelevant direction. The full NNLO (gauge-Yukawa-scalar) FP1 has 1 relevant direction (ϑ1) and 3 irrelevant (ϑ2, ϑ3, ϑ4); FP2 has 2 relevant (−ϑ4, ϑ1) and 2 irrelevant; FP3 has 2 relevant (−ϑ3, ϑ1) and 1 irrelevant (ϑ2). The paper's own sentence on the UV critical surface (p. 18): "The existence of relevant and irrelevant direction in the UV implies that the short-distance behaviour of the theory is described by a lower-dimensional UV critical surface."

---

extracted via: pdftotext -layout on https://arxiv.org/pdf/1406.2337 (curl to scratchpad ls.pdf); text layer dropped the epsilon glyph, so every equation containing epsilon was re-read from pdftoppm page renders (pages 9-22, 27-28) and transcribed from those images.
