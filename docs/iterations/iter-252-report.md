# Iteration 252 · continuous mass enclosure at the exact 120 angles

Status: complete

With the rank-two alignment 120, exact central angles and raw δ=±105° of 221, fixed normalization and \(r_\nu\in[0.0290,0.0308]\), both kinematic branches are disjoint from the mass target [2.999, 3.001] meV. At 16,384 subdivisions the equal-sign branch has an outward enclosure [2.936737442589, 2.996371594136] meV. The opposite-sign branch has an outward enclosure [3.446899326018, 3.514693300549] meV. Even the coarser 1,024-cell enclosure already proves disjointness. These are enclosures, not asserted exact extrema.

The scalar reduction avoids interval eigenvectors. For \(H=MM^\dagger\) and \(x=\epsilon e^{i\alpha}\), the alignment-120 matrix gives \(G=(HM)_{\tau\tau}=4+4\bar x\). If \(X_i=m_i(U_{\tau i}^{*})^2\), the equations \(X_2+X_3=1\) and \(\lambda_2X_2+\lambda_3X_3=G\) determine the complex tau ratio. The direction of \(U_{\tau2}^2/U_{\tau3}^2\) is that of \(\overline{\lambda_3-G}(G-\lambda_2)\). The resulting effective-mass cosine is enclosed by directed neighboring double values at each arithmetic step and square root, using exact radicals for the central Dirac phase. The method assumes standard binary64 round-to-nearest arithmetic and correctly rounded square root. Conjugating both α and the raw Dirac phase leaves the mass unchanged, so the two relative-sign cases exhaust the possibilities. The six separate Takagi controls, both signs at each of three splitting ratios, agree.

The charged 1–2 rotation and η leave the tau data invariant, so this is a kinematic exclusion within the stated assumptions, independent of charged-sector gates. It does not exclude the positive-margin 120 witness at finite angular tolerances. The input angles and fixed mass normalization are the exact recorded decimals, with initial outward conversion into binary intervals.

Reproduce with `python experiments/2026-12-11-iter252/enclose.py`. [Full output](../../experiments/2026-12-11-iter252/output-enclosure.txt).
