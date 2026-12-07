# Iteration 113 plan (2026-12-07): the universe-independent skeleton and the numbers that vary

Owner's lead (paraphrased from Polish): pi would be the same in every universe, so maybe it is a starting point; it need not be without influence on the other numbers. Reading: numbers in laws are of two kinds, mathematical (pi, e, fractions, roots; identical in any universe) and physical (the 28 inputs of iteration 106; they could differ). This iteration measures how much of the formulas' content is the first kind, how few of the second kind the laws use, and whether pi is tied to the second kind.

## Data and definitions (written before the run)

The 100 Feynman equations and the 20 bonus equations (`data/feynman-units/`, third-party). A variable is a **named universal constant** if its name is in this list, fixed now: `c` (speed of light), `G` (Newton's constant), `h`, `hbar` (Planck), `kb` (Boltzmann), `epsilon` (permittivity), `el_ct` (1/(4 pi epsilon)). Not included, because the same name stands for a generic quantity in some formulas: `q`, `m`, `alpha`, `H_G`, `mu_drift`. A formula contains **pi** if its text has the token `pi`.

## Measures

1. **Reach of the physical inputs.** How many formulas contain at least one named universal constant; which constants and how often; how many of the 28 inputs of the ledger are named at all (the list above covers c, h, k_B, G and the electric constant, so at most five of the 28 plus conventional constants).
2. **Where pi lives.** Among formulas that contain pi: the share with no named universal constant. Registered expectation, from the lead: at least 50% (pi belongs to the skeleton, not to the inputs).
3. **Does pi go with the inputs?** 2x2 table (pi present or absent; named constant present or absent), one-sided Fisher exact test, expectation: pi is more frequent with epsilon, el_ct, G, h or hbar than without, as iteration 20 found in the project's own corpus (2.3 times with the electric constants). The same test with `c` and `kb` only (no sphere or cycle convention) as a control: expectation no association.
4. **Convention check.** Because el_ct and epsilon carry the SI 4 pi, the test of measure 3 is repeated with el_ct and epsilon removed from the constant list (G, h, hbar only).

## Gate

Measure 3, both the full list and the control: reported as found; the lead is "supported" only if measure 2 holds and measure 3 is above chance for the full list and not for the control; otherwise the lead is recorded as not supported by this data. No gate for measure 1 (descriptive).

## Analytic part (arithmetic checked in the script)

The surface of the unit sphere in n dimensions is 2 pi^(n/2) / Gamma(n/2): n = 2, 3, 4, 5 give 2 pi, 4 pi, 2 pi^2, 8 pi^2 / 3. So pi itself is universal but the **power of pi in a geometric factor is n/2**: a ruler for the dimension of space, not a number to be derived. In a curved space the circle has circumference 2 pi sin(sqrt(k) r) / sqrt(k): pi stays, the ratio to the radius changes. Both are checked numerically.

## Limits written now

Two third-party textbook sets (one author's choices of laws), 120 formulas; named-constant list is mine; the overlap between constants and pi depends on the choice of units (SI against Gaussian), which measure 4 only partly controls. The lead concerns what nature does in other universes; the data only show which numbers the laws of this one use.
