# SEED. Two equal weights in an A₄ modular matrix

**Provenance.** Independent research note from the owner's working folder, written in Polish on 2026-12-07 and translated into English; see [`../README.md`](../README.md). Not a registered SEED iteration: there is no plan committed before the runs and no null; the integer-power catalogues are exploratory, as the note says. **Re-run for the repository (2026-12-07):** `microtest.py`, `mixing_check.py`, `texture_check.py`, `plan_run.py` and `texture_uncertainty.py` reproduce every number quoted below (2 of 216, the λ intervals, 0 of 64,000, the ceilings 0.012984 and 0.013233, the |V_ub| predictions 0.00346978, 0.001014 and 0.009717, 349 of 350 draws, the sum 3.796); details and the longer runs are in [`PLAN-RESULTS.md`](PLAN-RESULTS.md), last section. The scripts are byte-identical to the originals. The derived inequalities have not been checked by a second reader, and their priority in the literature is open (the note says so).

The results of the next iteration are in the [texture audit and the S′₄ benchmark](PLAN-RESULTS.md). The audit covers four sign pairs of the spectrum and an independent check of the CP phase at the published point.

## Scope

A first iteration of an independent study of a seed with a discrete part and a common continuous scale. I take matrices `Y_f = a_f D_f C_f` for the sectors `f = e, d, u`. Each `a_f` is a separate normalisation, `C_f` is the circulant matrix of stage III, and `D_f` multiplies its rows by positive weights. I even allow different `C_f` in the separate sectors. The constraints concern singular values, so they do not depend on `a_f` or on the order of rows. The model is here a condition on the matrices at one common scale, in the MS-bar scheme.

## Algebraic constraints

Let `G = C C†`, and let `t > 0` be the common squared norm of the rows of `C`. The diagonal elements of `G` are `t`, and the off-diagonal elements have a common modulus `|z|`. From the degree-two identity for modular forms of weight 2 and the triangle inequality for the Fourier spectrum, `σ_max(C)^2 ≤ tr(G)/2 = 3t/2`. I use the convention `σ_max ≥ σ_mid ≥ σ_min`. This carries over to two further inequalities:

- `σ_mid(C)^2 ≥ 3t/4`, because `σ_min(C)^2 ≤ σ_mid(C)^2`.
- `|z| ≤ t/2`, because the largest eigenvalue of any principal `2×2` block of `G` is `t + |z|`, and it does not exceed the largest eigenvalue of `G`.

**One suppressed row, `D = diag(s,1,1)`, `0 < s ≤ 1`.** The block of the two other rows of `D G D` has smallest eigenvalue `t − |z| ≥ t/2`. Eigenvalue interlacing gives `σ_mid(D C)^2 ≥ t/2`. At the same time `σ_max(D C)^2 ≤ 3t/2`. Hence `r = σ_mid/σ_max ≥ 1/√3 ≈ 0.577`.

**Two suppressed rows, `D = diag(s,s,1)`.** The inequality for singular values of a product gives `σ_mid(D C)^2 ≥ s² σ_mid(C)^2 ≥ 3s²t/4`. The largest singular value still satisfies `σ_max(D C)^2 ≤ 3t/2`. For the upper bound on the ratio, interlacing with the block of the two suppressed rows gives `σ_mid(D C)^2 ≤ s²(t + |z|) ≤ 3s²t/2`, and the unsuppressed row gives `σ_max(D C)^2 ≥ t`. Together:

`s/√2 ≤ r ≤ s√(3/2)`.

With a common `s`, the ratio of the largest `r` of the three sectors to the smallest cannot exceed `√3 ≈ 1.732`. This constraint also covers models that first choose `s` from a discrete catalogue labelled by an integer.

## Data and check

| Scale | `y_μ/y_τ` | `y_s/y_b` | `y_c/y_t` | largest ratio / smallest |
|---|---:|---:|---:|---:|
| `M_Z` | 0.0588704 | 0.0187730 | 0.0036815 | 15.991 |
| `10¹⁶ GeV` | 0.0588702 | 0.0212871 | 0.0032555 | 18.083 |

The version with one suppressed row fails already in each sector separately. With two suppressed rows there is no common `s` at any of the nine scales checked (central values). This is a comparison with tables of running couplings in the Standard Model. There is no own integration of the flow and no thresholds of new physics. [Antusch, Hinze and Saad, equation (2.4) and table 2](https://arxiv.org/abs/2510.01312).

In an SVD check of 10,000 samples of the complex curve `Y₂² + 2Y₁Y₃ = 0` and two control points, including a point whose matrix has rank two, I recorded zero violations of both bounds. The samples check the computation on the algebraic curve. They do not represent a distribution of the modulus `τ` in a physical theory.

## The discrete component of the seed

If a symmetry imposes separate integer suppression orders `p_f`, then `D_f = diag(s^{p_f}, s^{p_f}, 1)`. A first filter checks whether, at the common scale, the intersection of the intervals

`(r_f/√(3/2))^(1/p_f) ≤ s ≤ (√2 r_f)^(1/p_f)`

is non-empty. In the exploratory catalogue `p_f ∈ {1,…,6}` at `M_Z`, two of 216 assignments pass, in the order `(e,d,u)`:

| Powers | Interval of the common `s` |
|---|---|
| `(2,3,4)` | `[0.248406; 0.268618]` |
| `(3,4,6)` | `[0.379894; 0.403657]` |

This is a necessary condition for the middle ratios only. Uncertainties are not included in the filter. The number of admitted assignments depends on the chosen range of powers. Attaching numbers to assignments is bookkeeping. A physical hypothesis needs a symmetry that imposes these powers, and correct predictions for the other observations. There are modular realisations in which hierarchies do follow from the constraints of the construction, for example [Centelles Chuliá and co-authors](https://arxiv.org/abs/2606.25027).

## Second microtest. The same matrix shape in two sectors

If `C` has the same shape in the down sector and the lepton sector, one can allow completely independent suppressions `x_d` and `x_e` in `D_f = diag(x_f, x_f, 1)`. This covers arbitrary powers of `s`, when `x_f = s^{p_f}`. From the determinant and the Frobenius norm,

`P_f = (y_1 y_2 y_3)/(y_1² + y_2² + y_3²)^(3/2) = K x_f²/(1 + 2x_f²)^(3/2)`,

where `K = |det C|/t^(3/2)` is common and cancels in the ratio `P_d/P_e`. Rank three follows here from the positive observed couplings. The function `x²/(1 + 2x²)^(3/2)` increases on `(0, 1]`, so the earlier intervals for `x_f` give the upper bound `P_d/P_e ≤ 0.306536` at `M_Z`. The data give `1.083148`. This rejects a common shape `C` even with two freely chosen suppressions. In particular both power assignments of the table still need separate shapes `C_f` or another mechanism for building the matrices. The comparison concerns central values at `M_Z`. The version with different shapes and its effect on CKM remains open.

The modular form and the matrix convention come from [the paper of Feruglio](https://arxiv.org/html/1706.08749). Status of the result: a derived constraint on this family of matrices, a numerical check and an exploratory filter. The priority of the derived inequality is not established.

## Third microtest. Inverting the model to determine λ

I identify `λ` with the previous `s` and write `x_f = λ^{p_f}`. (This λ is a suppression parameter of the texture, not the Higgs quartic of the repository's README.) This time I use both ratios `h = y_1/y_2` and `r = y_2/y_3` in each sector. The shapes `C_f` may again be arbitrary and different, as long as they satisfy the modular condition of stage III.

From the earlier upper bound on `σ_mid(D C)` and from `σ_min(D C) ≥ x σ_min(C)` it follows that `σ_min(C)^2 ≤ (3t/2)h²`. Since `tr(C C†) = 3t` and `σ_max(C)^2 ≤ 3t/2`, I get `σ_mid(C)^2 ≥ (3t/2)(1 − h²)`. In turn `σ_max(D C)^2 ≤ tr(D C C† D) = t(1 + 2x²)`. Combining and solving the inequality for `x` gives a necessary interval:

`r / √(3/2) ≤ x ≤ r / √[(3/2)(1 − h²) − 2r²]`, when the expression under the root is positive.

After substituting `x_f = λ^{p_f}`, the earlier assignments give at `M_Z` the following intervals (central values, rounded digits):

| Powers `(e,d,u)` | λ from leptons | λ from down quarks | λ from up quarks |
|---|---|---|---|
| `(2,3,4)` | `0.219243–0.219498` | `0.248406–0.248531` | `0.23415017–0.23415081` |
| `(3,4,6)` | `0.363594–0.363876` | `0.351862–0.351994` | `0.37989448–0.37989518` |

None of the 64,000 assignments `p_e, p_d, p_u ∈ {1,…,40}` gives an intersection of the intervals. The result held when I allowed a simultaneous, independent shift of each Yukawa value by its published marginal `±1σ`. That is a rectangular envelope of these intervals, with no inference about their joint confidence level. I also checked the stronger inequality on a set of 10,002 samples of the modular curve, with no violations. The range of integer powers is exploratory. The result concerns a matrix form imposed directly at `M_Z`. The value of `λ` itself also depends on the convention for the powers: `λ → λ^(1/k)`, `p_f → k p_f` leaves all suppressions `x_f` the same.

The computations can be reproduced with `python microtest.py` in this folder with NumPy installed.

## Fourth microtest. Large powers and an independent condition from CKM

As the maximum exponent grows, the first intersection of the necessary intervals for central masses is the triple (162, 223, 310), with λ in [0.9814415605; 0.9814415953]. For the rectangular envelope of the marginal ±1σ the first is (24, 33, 46), with λ in [0.88119548; 0.88130074]. The criterion concerns necessary inequalities and does not construct a matrix. More generally, for any three points inside the admitted intervals of suppressions one can take λ = exp(−δ) and round −log(x_f)/δ to integers. The error in the logarithm of the suppression is at most δ/2. Widening the range of powers therefore guarantees such hits.

I check a separate prediction under the assumption that the suppressions act on left-handed fields in a common basis of both quark sectors. The shapes C_u and C_d and the positions of the unsuppressed rows may differ. After dividing the Gram matrix by t, its block of the two suppressed rows B has norm ≤ 1.5x², the element in the distinguished row is 1, and the vector coupling the blocks w has norm ≤ x/√2, because |z| ≤ t/2. The largest eigenvalue L ≥ 1. For the eigenvector of the heavy state (v, b) we have (L − B)v = wb. Hence the tangent of the angle θ with the distinguished axis is ‖v‖/|b| ≤ x/[√2(1 − 1.5x²)] in the range of x studied.

With a common axis the angle between the top and bottom states does not exceed θ_u + θ_d, so |V_cb| ≤ sin(θ_u + θ_d). With orthogonal axes |V_tb| ≤ sin(θ_u + θ_d). The upper bound from the masses is 0.012984 centrally, 0.013233 after widening to the ±1σ envelope. The data give |V_cb| = 0.04193 and |V_tb| = 0.99911. With the condition imposed at M_Z both orientations fail, regardless of how the x_f are generated. The result needs a choice of chirality. For right-handed weights, or with an extra relative rotation of the left-handed sectors, a separate computation is needed. Reproduction: `python -B mixing_check.py`. The angle data come from equation (5) of [Antusch, Hinze and Saad](https://arxiv.org/html/2510.01312v2).

## Plan for a model with rotated left-handed axes

If the earlier constraints on the deviations of top and bottom from their axes are kept, then for the angle between the axes β and the angle between the states γ one has |β − γ| ≤ θ_u + θ_d. Inserting γ = arccos|V_tb| = 2.4124° from the central CKM and the earlier envelope 0.7583° gives the necessary range 1.65°–3.17° at M_Z. This is a geometric condition of this construction, computed without propagating CKM uncertainties. A unitary left rotation preserves all singular values, so the separate mass mismatch in the catalogue of small powers has to be cured separately.

The reference point to reproduce is the published [S′₄ construction of Petcov and Tanimoto](https://arxiv.org/abs/2601.04529), with nine real parameters and ten quark observables. Reproducing it needs the same thresholds, scale, mass definitions and CKM set. The next attempt will use a U(2)³ structure with two matrices of the light families and a common vector linking them to the third. We count the real physical parameters after changes of basis, compare four mass ratios and four CKM parameters at fixed normalisations, and set aside chosen observations before the fit. A particular test of reduction will be the prediction of |V_cb| after fixing the parameters from other data. The CP phase needs an extra test. This is a programme; agreement of the extended model remains to be checked.

## Fifth microtest. A common deformation and the omitted |V_ub|

In minimal U(2)³, Δ_u and Δ_d alone cannot generate polynomially a vector V transforming as (2,1,1). Independent elements −I in the right SU(2) groups force an even number of factors of each kind Δ_f, with conjugates, in an expression that is a right singlet. The total number of left doublets is then even, so the element −I of the left group acts as +1. On V it acts as −1. Under these assumptions an extra field or symmetry-breaking structure is needed.

As a separate effective model at M_Z I used Hermitian textures with zeros at positions (1,1), (1,3), (3,1) in both sectors. For each matrix I impose the spectrum (−y_1, y_2, y_3) and choose a parameter d_f = 1 − (Y_f)_{33}/y_3. The elements (1,2), (2,3) and (2,2) follow from the determinant and the characteristic polynomial. Two relative phase angles between the sectors remain. Setting d_u = d_d is a test assumption. In the standard U(2)³ model it does not follow from symmetry. [Fritzsch, Xing and Zhang](https://arxiv.org/abs/2111.06727).

With a common d, fitting |V_us|, |V_cb| and J to the central data gives a predicted |V_ub| = 0.00346978. The different solutions found gave the same result to 10⁻⁸, although d itself may differ. The reference value is 0.00370 ± 0.00008, so the deviation is 2.88 times the quoted uncertainty of |V_ub| alone. This is not a joint statistical significance. Including all four observables with a common d gives a sum of squared deviations of 3.796, weighted by marginal errors. With separate d_u and d_d I reproduce all four central numbers numerically, using four mixing parameters. The central masses are an input, so agreement of the masses serves as a check of the implementation.

The microtest uses data at M_Z, without a common covariance matrix, propagation of mass errors, or a rigorous guarantee that all solutions are found. Reproducing the published S′₄ point is a separate task. Reproduction: `python -B texture_check.py`. [Data of Antusch, Hinze and Saad](https://arxiv.org/html/2510.01312v2).

## Sixth microtest. A prediction without using J

The previous test used J together with two CKM moduli, and J depends multiplicatively on sin θ13 and sin δ. As an input, J carries part of the information about the omitted |V_ub|. This time I condition the model on sin θ12, sin θ23 and δ from equation (2.5), and check sin θ13 = |V_ub|. These are separate CKM coordinates. Their common origin in the UTfit fit may still cause correlations. I use the spectrum sign (−,+,+) in both textures and impose a common d at M_Z.

I ran 220 starts from different points. The four central solutions found group into two predictions. I followed each branch through 350 common draws of independent normal distributions for the masses and the four CKM coordinates, with standard deviations from the publication. The draw of sin θ13 serves only to compute the difference between measurement and prediction.

| d in the central solution | Central modulus V_ub | Envelope of the empirical 2.5–97.5% quantiles of the prediction in both branches |
|---|---:|---:|
| 0.04127 and 0.28887 | 0.001014 | 0.000542–0.001614 |
| 0.76975 and 0.86343 | 0.009717 | 0.008446–0.011010 |

In both groups all successful draws gave a discrepancy of the same sign within the group. The first branch converged in 349 of 350 draws, the others in 350. This is a sensitivity analysis with independent marginal distributions and local branch tracking. It gives no global significance and no guarantee that the solutions are complete. The reference value is 0.00370 ± 0.00008. [Antusch, Hinze and Saad](https://arxiv.org/html/2510.01312v2).

Fitting the four coordinates with a common d, at central masses and diagonal weights, from these starts gives a local minimum of the sum of squared deviations of 54.21. The compromise point gives the phase δ = 1.2975 rad against the reference 1.139 ± 0.023 rad. A check with separate d_u = 0.155704 and d_d = 0.166319 reproduces all four central numbers. The difference of about 0.0106 belongs to one solution in this basis and this sign convention. It illustrates the degree of freedom needed and is not to be read as a universal constant.

Plan for further tests. First check whether the result holds for the other admissible sign conventions and with a common covariance or with the measured angle and phase data. Then reproduce the S′₄ benchmark with the running to the measurement scale. Only then test a concrete relation that fixes d_d − d_u or the orientation of V from a representation of the family symmetry fixed in advance. In the first test of that relation, leave |V_cb|, |V_ub| and, if the parameter count allows, an independent CP observable to be predicted. Reproduction: `python -B texture_uncertainty.py`.
