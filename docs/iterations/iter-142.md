# Iteration 142 plan (2026-12-07): seed families SEED-01 and SEED-02 on the nine charged-fermion masses

Branch plan: [`../plan-lambda.md`](../plan-lambda.md); the families are those of [`../seed-function.md`](../seed-function.md) section 7. Committed before the recorded run. Numbers 142 and probe 182 are provisional. The owner's goal ("iteruj wszystko ... sprawdz w pelni czy lambda i seed sa mozliwe") is taken as opening this test against the stopping rule and the closed branch X.2 of `plan-tree.md`; that branch says flavour numerology reopens only with quark masses known to 4.6e-4, so the result is expected to be inconclusive by construction and is run to put a number on it, not to look for a formula.

## Family (fixed here, before any fit)

One seed s and integer charges: ln m_i = c - s n_i, n_i integer, for the nine masses of `data/pdg-2024/values.md` (e, mu, tau pole; u, d, s at 2 GeV; c(m_c), b(m_b); t direct, 172.57 GeV), in natural-log units. SEED-01 (powers of a base) and SEED-02 (exponentials exp(-B_i/λ) with B_i = s λ n_i) are this one family written two ways. The seed s is restricted to [1.2, 3.0] (ε = e^-s between 0.30 and 0.05; the Cabibbo ratio 0.22 lies inside), c to [0, s), both on a grid of 0.001 (s) and s/200 (c).

## Statistic

For each (s, c): n_i the nearest integer, residual r_i = (c - ln m_i) / s - n_i in units of s; statistic Q = min over (s, c) of the root mean square of r_i (a random mass has r uniform in ±1/2, RMS 0.289). Cost charged, not gated: each charge n_i needs about log2 of the spread of n_i, summed in bits.

## Controls

- **Planted (S-G0)**: nine masses built as ln m_i = c0 - 2.0 n_i with random integers and noise of 3% (0.03 in log): the fit must return Q below 0.05 and s within 0.05 of 2.0 (or an integer fraction of it).
- **Null (S-G1)**: 5,000 sets of nine log-uniform masses with the smallest and largest fixed at m_e and m_t (seven interior points drawn on the same span), same statistic, seed 2026142. p = (1 + number with Q ≤ Q_obs) / 5001.

## Reading fixed in advance

p < 0.01 → a lead (the family describes the masses beyond chance, and the cost in bits is set against the gain, since each integer is a free choice); p ≥ 0.01 → SEED-01/02 are not supported on these inputs, recorded in `negatives.md`. Either way no formula enters `findings/`, and the test is not out-of-sample: the family is judged only on the data it is fitted to, which is why a pass would still be a lead.

## Limits known before

Mixed schemes (pole, MS-bar at 2 GeV, MS-bar at the mass); masses at one low scale, not at a common high one; the null fixes only the span; the integers are free; no hold-out. One analyst.
