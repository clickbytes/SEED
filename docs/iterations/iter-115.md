# Iteration 115 plan (2026-12-07): are the discrete inputs (colours, neutrino content) forced by consistency?

Graph node C of the owner's step graph: does anomaly cancellation depend on the number of colours? Iteration 114 showed that, for 3 colours and one generation, the hypercharges and so the charges 2/3, -1/3, -1 and the neutrality of hydrogen are forced. This iteration asks whether 3 colours itself, or the charge pattern, is forced.

## Setup (written before the run)

One generation of left-handed Weyl fields: Q (N_c colours, SU(2) doublet), u^c, d^c (N_c, singlets), L (doublet), e^c (singlet). Hypercharges unknown: y_Q, y_u, y_d, y_L, y_e, normalised by y_e = 1 (electron charge -1 with Q = T3 + Y). Conditions: SU(N_c)^2 U(1), SU(2)^2 U(1), gravitational U(1), U(1)^3, solved symbolically for N_c = 1 to 9. The SU(N_c)^3 anomaly cancels for any N_c (one fundamental doublet pair against two antifundamentals); the Witten SU(2) anomaly requires an even number of doublets, N_c + 1 even, so N_c odd; both are stated, the second is treated as an extra condition.

## Measures and gates

1. **G1 (closed form):** the solver's solutions for each N_c equal the closed form y_L = -1/2, y_Q = 1/(2 N_c), y_u = -(N_c + 1)/(2 N_c) ... (derived by hand before the run: Q_u = (N_c + 1)/(2 N_c), Q_d = (1 - N_c)/(2 N_c)) up to the relabelling of u^c and d^c. Report any other solution, including for even N_c.
2. **G2 (neutral atoms):** for every N_c, find the baryon compositions (n_u, n_d), n_u + n_d = N_c, of integer charge and whether a baryon of charge +1 exists that makes an atom neutral with the electron. Expectation written now: for odd N_c baryon charges are integers and a +1 baryon exists, so hydrogen neutrality does not single out N_c = 3; for even N_c baryon charges are half-odd-integers.
3. **G3 (neutrino extension):** add a singlet nu^c of hypercharge y_n and report the dimension of the solution set (expectation: a free parameter appears, the hypercharge of B - L type), and what fixes it (neutrality of the neutrino).
4. **Generations:** anomaly conditions are per generation; report that they do not fix the number of generations (stated, not computed beyond the equations being identical per generation), and the standard asymptotic-freedom bound N_f < 11 N_c / 2 for flavours (from memory) for N_c = 1..9 as context.

## Reading rule

The class "discrete inputs" is called **forced** only if anomaly cancellation (with Witten) leaves a unique N_c; it is called **not forced** if more than one N_c is consistent. Neither reading changes the count of 28 continuous inputs.

## Limits written now

Anomaly cancellation is necessary, not sufficient, for a consistent theory; gravitational and global anomalies beyond Witten's are not examined. The hypercharge solutions assume the field content fixed above (only the number of colours varies); other contents (extra fermions) change everything and are only touched by G3.
