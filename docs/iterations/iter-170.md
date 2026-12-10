# Iteration 170 · can any breaking strength recover the direct quark decay ratio?

Probe 209. [Iteration 169](iter-169-report.md) ended at the boundary of the Z grid. The members of the published branch have 0 <= delta <= y-x, where x=m1/m3 and y=m2/m3 in each sector. Test the whole branch, including unequal up/down Z and arbitrary diagonal relative phases, with a bound on R=|Vub/Vcb|. This post-169 follow-up already knows the experimental values and cannot constitute a prospective prediction.

## What was read

[Mondragón and Rodríguez-Jáuregui](https://arxiv.org/pdf/hep-ph/9906429), eqs. 2.3–2.6 and 3.3–3.11 for the matrix and eigenvectors. [Fritzsch and Xing](https://arxiv.org/pdf/hep-ph/0212195), discussion of four-zero textures in their introduction and near eqs. 20–21: weaker hierarchies can lift R. The broad effect is known; the test here quantifies one restricted branch at the registered modern inputs.

## Inequality to check

Let U and D be real orthogonal matrices of eigenvectors in (light,middle,heavy) order, V=U.T P D for any unitary diagonal P, and v=|Vcb|. Use the signed spectrum (x,-y,1). The (1,1) and (1,3) texture zeros give A_f=sqrt(x_f y_f/(1-delta_f)) and D_1b=A_d D_2b. Put k=U_2u/U_2c. The second weak-basis component cancels in Vub-k Vcb. Orthogonal minors bound the two remaining coefficients in modulus by 1/|U_2c| and |U_1t|/|U_2c|. The first-row eigen-equation also gives |U_1t|=A_u |U_2t|. From P D=U V, |D_2b| <= |U_2u| R v + v + |U_2t|. Thus, for any bounds |k|<=K, |U_2c|>=C, |U_2t|<=H (and |U_2u|<=1),

    R <= [K + A_d/C + (A_d+A_u) H/(C v)] / [1-A_d/C],  provided A_d<C.

Eqs. 3.7–3.11 imply K=sqrt(x_u/y_u), |U_2c|²=(1-delta_u/(1+y_u))/(1+x_u/y_u), and |U_2t|²=delta_u/[(1+y_u)(1-x_u)]. To obtain a bound over an entire box, replace masses, ratios and delta by their conservative extrema in each term separately. For delta_f <= kappa*(y_f-x_f) use delta_max=kappa*y_max. Use C²=(1-delta_up_max)/(1+max(x_u/y_u)) and H²=delta_up_max/(1-x_up_max). This loses tightness but holds on the box.

## Precommitted decisions

- Inputs: M_Z Yukawa marginal ranges from [Antusch et al. eq. 4](https://arxiv.org/html/2510.01312v2), from zero to three marginal errors coordinatewise. Use v>=0.035, deliberately lower than the three-error lower edge of the direct exclusive determination |Vcb|=0.0389(7) ([PDG 2026 eq. 75.19](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-vcb-vub.pdf#page=8)). Use the same Lambda_b and Belle diagnostic intervals as 169. This comparison shares conventional low-energy CKM normalisation with the flavour inputs; no joint covariance significance. Report separately the v at which the primary three-error lower edge would first become accessible to this upper bound. No claim about every scale or every four-zero texture.
- G0: independent direct diagonalisation control. Draw 4,096 cases with seed 17001, six independent Yukawas uniformly in their three-error box, independent deformations uniformly from zero to y-x, and arbitrary diagonal phases. Include the four pairs of zero/maximum deformations at central masses. Check the exact formula identities for K as an upper bound, |U_2c| and |U_2t|, the cofactor cancellation bound, and the final bound wherever v>=0.035. Require maximum violation <=1e-10, nonzero accepted random count and both endpoint types covered. An instrument failure prevents any physical reading.
- G1: if the three-error-box R upper bound at kappa=1 is below the primary three-error lower edge, exclude this branch within those stated tolerances. Otherwise report an inconclusive bound. Repeat the arithmetic for the secondary Belle determination. As a sensitivity diagnostic, give the first kappa in [1,8] for which this loose bound reaches the primary lower edge and its central value. If no crossing occurs, report it. A crossing is only a necessary condition.
- Exact dependence on the measured flavour inputs and the explicit analytic bound replace a finite optimiser and a search p-value here. No bits or discovery status are awarded. A successful no-go bound eliminates this branch from future RL runs.
