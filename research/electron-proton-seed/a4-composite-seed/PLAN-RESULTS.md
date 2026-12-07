# SEED. Results of the CKM research graph

**Provenance.** Independent research note from the owner's working folder, written in Polish on 2026-12-07 and translated into English; see [`README.md`](README.md) and [`../README.md`](../README.md). Not a registered SEED iteration. Re-run status for the repository is given at the end.

## Data and convention

The data at M_Z are the MS-bar couplings and CKM coordinates of equations (4)–(5) of Antusch, Hinze and Saad. The draws use the published marginal uncertainties as standard deviations of independent normal distributions. The materials checked contain no common samples or covariance matrix matching these inputs. The results of the draws are a sensitivity analysis. The GUT data come separately from table 4 of Petcov and Tanimoto, for an SUSY threshold at the unification scale. [Data at M_Z](https://arxiv.org/html/2510.01312v2) · [GUT benchmark](https://arxiv.org/html/2601.04529v1#S8.SS4)

The implementation sorts singular values in increasing order and builds CKM from the left vectors. Matrices published in the R–L convention go to the L–R convention by Hermitian conjugation. The tests cover identical bases, a pure 2–3 rotation, four quadrants of the phase, arbitrary field phases, unitarity, and the correctness of the texture spectra for both signs and at its boundaries.

## Textures at M_Z

For positive C and non-zero masses, the determinant of the Hermitian texture is −A²C. After choosing a positive heavy eigenvalue, exactly one of the two light ones is negative. For signed eigenvalues ℓ the formulas follow from the determinant and the characteristic polynomial at C: A² = −∏ℓ/C, B² = −∏(C − ℓ)/C and the element (2,2) = ∑ℓ − C. The domain of C runs from the positive light eigenvalue to 1 after normalisation.

For each sign pair there were two runs with 1,024 starts, including starts near the edges of the domain. The first fits s12, s23 and δ. Each branch found was then tracked locally through 1,000 common draws. The second fits all four coordinates at central masses and diagonal weights. The signs in the table refer to the lightest quark in each sector. Each row has four central solutions and two distinct predictions of s13.

| Signs up, down | Central predictions of s13 | Minimum found of the sum of squares for four coordinates |
|---|---:|---:|
| −, − | 0.001014 and 0.009717 | 54.21 |
| −, + | 0.000356 and 0.006701 | 47.30 |
| +, − | 0.000856 and 0.006243 | 24.99 |
| +, + | 0.000537 and 0.010301 | 87.05 |

In every branch found, the middle 95% of the difference between the drawn reference s13 and the prediction lies on one side of zero. The variant with separate deformations reproduces all four central numbers as a check. This audit gives no global proof that solutions are absent and no statistical significance with the full covariance.

## The modular point and the reduction gate

The inputs were transcribed from equations (125)–(127). q4 was computed from τ, the row normalisation from equations (20) and (36), and the matrices from (22) and (38). Direct diagonalisation and the leading-order formulas were compared with table 4. SVD reproduces the four mass ratios and three angles within the recorded tolerance. This is a test at the GUT scale, with no own RG integration.

| Reading of the phase at the published point | Phase |
|---|---:|
| Table 4, column Fit | 65.7° |
| Direct SVD, standard δ from sine and cosine | 114.40° |
| Independent invariant of the unitarity triangle γ | 114.35° |
| Complex argument from equation (98), leading approximations | 114.05° |
| Principal value of arcsin from equation (103) | 65.95° |

Equation (103) determines the sine. The principal value of arcsin lands near the table, while computing the quadrant from the matrix and independently from (98) points to the second quadrant. This is a documented discrepancy for the given data and convention; it does not settle its cause in the authors' computation. The gate of full reproduction stays closed. The code for the test g_d = ±i contains a search over five inputs and a readout of three predictions after the parameters are frozen. This test runs only after the benchmark passes.

(Note added in translation: 114.4° and 65.7° are supplementary angles, 180° − 114.4° = 65.6°, which is what an arcsin quadrant ambiguity would produce. That fits the note's reading but is not a check of the authors' computation; it should not be reported to them as an error without a second reader.)

## The U(2)³ mechanism

Under the right SU(2) subgroups, the objects Δ_u and Δ_d change sign under the action of the corresponding central element −I. A polynomial in Δ_u, Δ_d and their conjugates that is a singlet of both right groups has an even number of factors of each kind. Each such factor also changes sign under the central −I of the left group. The whole polynomial is therefore even under this element and cannot transform as a left doublet X.

After an independent X in the representation (2,1,1) is introduced, the upper-right block of Y_f is proportional to x_f X. In the limit of light masses the heavy left vector is the normalised (x_f X, 1). To first order the relative rotation vector gives the difference (x_d − x_u)X, up to a sign convention and a rotation to the basis of the light quarks. The norm fixes the total mixing with the third family. The projection on the up and charm directions fixes how it divides. The CP phase depends on the relative phases with the light blocks. Separating the norm of X from the factor x_d − x_u is a convention without an independent normalisation. [Minimal U(2)³ breaking](https://arxiv.org/abs/1105.2296)

## Reproduction and decision

From the folder of this file, with NumPy available:

```text
python -B plan_run.py self-test
python -B plan_run.py texture-central
python -B plan_run.py texture
python -B plan_run.py
```

A common deformation at M_Z still gives no solution found that agrees with the omitted s13. In the modular branch, the condition for further testing is to settle the convention or the source of the phase discrepancy in the benchmark. In the U(2)³ branch, the new orientation of the doublet X relative to the light matrices remains to be predicted. These two conclusions concern separate scales and models.

## Re-run for the repository (2026-12-07)

All seven commands were run on a copy of the byte-identical scripts (NumPy from the repository's environment), and every number quoted in this note and in [`README.md`](README.md) came out as stated:

- `microtest.py`: 10,002 cases with 0 violations of each bound (one and two suppressed rows); the nine-scale table (spread 15.991 at M_Z to 18.083 at 10^16 GeV); 2 of 216 power assignments; the common-shape bound 0.306536 against 1.083148; the lambda intervals; 0 of 64,000 at central values and in the 1-sigma box.
- `mixing_check.py`: first intersections (162, 223, 310) and (24, 33, 46); ceilings 0.012984 and 0.013233 against |V_cb| = 0.04193 and |V_tb| = 0.99911.
- `texture_check.py`: |V_ub| = 0.00346978 with a common d; sum of squares 3.796 for four observables; separate d reproduce all four.
- `texture_uncertainty.py`: two predictions 0.001014 and 0.009717; first branch 349 of 350 draws, the others 350 of 350; quantile envelopes as in the table of the README.
- `plan_run.py self-test`, `texture-central`, `texture`: conventions pass; the four sign pairs give the minima 54.21, 47.30, 24.99 and 87.05 and the predictions in the table above; every branch converged in 942 to 1,000 of 1,000 draws, with the 95% range of the gap on one side of zero.
- `plan_run.py`: SVD delta 114.40 deg, gamma 114.35 deg, equation (98) 114.05 deg, principal arcsin 65.95 deg; "Reduction gate closed: Table 4 reproduction outside tolerance".

Reproduction is not verification: the inequalities, the conventions and the reading of the published benchmark have not been checked by a second reader.
