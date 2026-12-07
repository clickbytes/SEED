# Iteration 124 plan: how special is the content of the Standard Model (written before any enumeration)

Branch C of [`plan-tree.md`](../plan-tree.md). Prior art (probe 159, [`prior-art.md`](../prior-art.md)): counting anomaly-free chiral sets is known work. **This is a recomputation, no novelty is claimed.** Kind: exact enumeration (mathematics), not a statistical test; no finding enters `findings/`.

## 1. Space and unit of the result

- Gauge group SU(3) x SU(2) x U(1). Fields are **left-handed Weyl multiplets** with colour type 1, 3 or 3bar, SU(2) dimension 1 or 2, and hypercharge y = k/6 with integer k, |k| <= 12 (|y| <= 2). Six types: (1,1), (1,2), (3,1), (3bar,1), (3,2), (3bar,2).
- A **set** is a multiset of n multiplets. Sizes n = 3, 4, 5, 6 (the Standard Model generation has 5; with a neutrino conjugate 6).
- **Unit of the result: a primitive set up to permutation and an overall sign of y** (gcd of all k equal to 1, so an overall rescaling is not counted again; y -> -y is the automorphism of U(1)). Counts are per unit. A set of several identical generations is not a new unit: the Witten condition is applied to one family and a statement for g generations is made in the report as arithmetic only (g (N_c + 1) even).
- **Chiral and non-trivial:** a set is dropped if it contains a field and its conjugate partner (colour conjugate, same SU(2) dimension, opposite k), or two copies of a self-conjugate type (k = 0 with colour 1), or any singlet (1,1) with k = 0 (a sterile field is not content), or has all k = 0.
- **Anomaly conditions** (all must vanish): SU(3)^3 (number of 3 minus number of 3bar, weighted by SU(2) dimension), SU(3)^2 U(1), SU(2)^2 U(1), U(1) gravitational, U(1)^3, and the **global SU(2) anomaly** (the number of doublets, counting colour, is even). No other anomaly is imposed.
- **Label swaps and conjugation:** the multiset of left-handed fields is the unit; replacing a field by its conjugate gives a different (right-handed) field and so a different set, except through the overall y -> -y. Relabelling of fields with identical (type, k) is the permutation already divided out.

## 2. Questions, registered before the run

For each set found (n = 3 to 6):

- **C.2.1** it is anomaly-free and chiral as defined above (this is the enumeration itself; count by n).
- **C.2.2 every fermion can get mass from one scalar doublet.** There is a hypercharge Y_H = h/6 (h in 1..12) such that every multiplet takes part in at least one gauge-invariant Yukawa term with H or its conjugate: a pair of one SU(2) doublet and one singlet with colour product containing the identity and k_a + k_b = +-h. (Mass terms without a Higgs between fields are excluded by chirality.)
- **C.2.3 accidental global U(1)s.** The dimension of the space of U(1) charge assignments on the n multiplets and on H that leave all Yukawa terms of C.2.2 invariant (for the Y_H found, the smallest h if several), minus 1 (hypercharge itself). For the Standard Model generation this is 2 (baryon and lepton number); it is computed, not assumed.
- **C.2.4 embedding in SU(5).** The set is a union of copies of 10 = {(3,2,1/6), (3bar,1,-2/3), (1,1,1)} and 5bar = {(3bar,1,1/3), (1,2,-1/2)} with hypercharges multiplied by a common rational factor. This is a proxy: embeddings in other simple groups are not tested.
- **C.2.5 minimality:** the smallest n at which a set with C.2.2 exists, and whether the observed generation is the only one at that size.
- **C.2.6 (added after the external review) hydrogen and deuterium:** for each set with the skeleton of the Standard Model (types Q, u^c, d^c, L, e^c, optionally a neutrino singlet) and Y_H = 1/2 after normalising y to Y_H, compute the charges Q = T3 + Y of the proton uud, neutron udd, hydrogen and deuterium. Report how many sets have a neutral hydrogen and how many of those have a charged neutron. Expected from the erratum of iteration 115: 0 and 0 for the observed set, 0 and epsilon along B - L.

Reading rule: **(a)** if the observed generation is the only set with C.2.2 at its size n = 5, or the only one with C.2.2 and C.2.3 equal to 2, the properties of the observed set are a pointed-out coincidence and the question "why" stays open; **(b)** if several sets share all properties, the observed content is one of a family, and the report lists the others; **(c)** a count of sets is never read as a probability: the space is a choice (grid bound 12, six types), and the list of types, the bound and the n range are limits of the statement.

## 3. Controls (all must be met before the table is read)

- **K1** the observed generation (k = 1, -4, 2, -3, 6 for Q, u^c, d^c, L, e^c) appears at n = 5, passes C.2.2 with h = 3, and C.2.3 returns 2.
- **K2** a vector-like pair planted into a copy of the observed set is rejected by the chirality filter; a set with an odd number of doublets is rejected by the global SU(2) filter; a set with a deliberately wrong cubic sum is rejected.
- **K3** members of the family of the erratum of iteration 115 (Standard Model plus a neutrino conjugate with y_n = a, shifted by a B - L), brought to primitive integers k. a = 1/2 (k = 2, -5, 1, -6, 9, 3 for Q, u^c, d^c, L, e^c, nu^c) and a = 1 (primitive form 1, -2, 0, -3, 4, 2) must appear at n = 6. a = -1/2 must be **rejected by the chirality rule** (its e^c and nu^c form a vector-like pair, k = +1 and -1) and a = -1 **by the sterile-singlet rule** (e^c at k = 0); both rejections are part of the control (revision written before the run, from hand arithmetic on the family).
- **K4** the enumeration gives the same count as an independent brute force over all ordered 5-tuples for the types of the observed skeleton (checked on that one skeleton).
- **K5** the minimal chiral set size is not below 3 (a lone chiral multiplet cannot be anomaly-free) and n = 3 and 4 solutions, if any, are printed in full so they can be compared with the statement of the literature (the minimum there is 3 chiral multiplets in a restricted setting).

## 4. Limits written now

Grid 1/6 and |y| <= 2 exclude other solutions; SU(3) and SU(2) dimensions are cut at 3 and 2; hypercharge denominators other than 6 are not searched; the count depends on all of these. n = 7 and above are not enumerated. A set is called "special" only inside this space. Scalars other than one doublet (extra Higgs fields, singlets that could give Majorana masses) are not considered for C.2.2.
