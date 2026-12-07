# Iteration 115 report (2026-12-07): are the discrete inputs forced by consistency?

Plan: [`iter-115.md`](iter-115.md) (field content, conditions, gates and expectations written before the run). Script and output: `experiments/2026-12-07-iter115/colours115.py`, `output-iter115.txt`. Probe 148.

## Results

| gate | result | expectation | verdict |
|---|---|---|---|
| G1 closed form | for every N_c = 2 to 9 the solver gives exactly two solutions, the closed form y_L = -1/2, y_Q = 1/(2 N_c), Q_u = (N_c + 1)/(2 N_c), Q_d = (1 - N_c)/(2 N_c) and the same with u^c and d^c swapped; N_c = 1 has no SU(N_c)^2 U(1) condition and gives a one-parameter family instead | closed form | **met** (N_c = 2 to 9) |
| G2 neutral atoms | odd N_c (1, 3, 5, 7, 9): all baryon charges are integers and a baryon of charge +1 exists, so a neutral atom with the electron exists; even N_c (2, 4, 6, 8): all baryon charges are half-odd-integers, no +1 baryon | odd yes, even no | **met** |
| Witten SU(2) anomaly | the number of doublets, N_c + 1, must be even, so N_c odd; in this content the solver alone allows even N_c, Witten removes them | N_c odd | consistent with G2 |
| G3 right-handed neutrino | with a singlet nu^c of hypercharge y_n, N_c = 3: three solution families, each with a free parameter (the B - L direction); the Standard-Model assignment is the point y_n = 0 of the second family, equivalently the third | a free parameter | **met** |
| generations | the conditions are sums over the fields of one generation, identical for each; they do not fix the number 3 | not fixed | stated |

## Reading, with the rule of the plan

- **The charge pattern is forced given the number of colours, and the quark-lepton link is the reason.** The condition N_c y_Q + y_L = 0 ties the lepton hypercharge to the quark hypercharge through N_c, so the electron charge and the quark charges cannot be chosen independently. For every odd N_c the proton-electron neutrality works, with quark charges (N_c + 1)/(2 N_c) and (1 - N_c)/(2 N_c).
- **The number of colours is not forced.** Anomaly cancellation with the Witten condition leaves every odd N_c: 1 (degenerate, no strong force), 3, 5, 7, 9 are all consistent. Three is the smallest odd number with a non-abelian colour group, not the only one. By the rule written in the plan, **the discrete input N_c is not forced** by consistency; neutral atoms do not single it out either.
- **The number of generations is not forced** by anomaly cancellation; it needs a different argument (for CP violation at least three, from memory, not examined here).
- **The charge pattern is forced only if the neutrino singlet is absent or neutral.** If a right-handed neutrino with its own hypercharge is allowed, the charges become a one-parameter family; the observed pattern is then a choice of y_n = 0 (the neutrino is electrically neutral), which is an observation, not a consequence of consistency.
- **Count.** The 28 continuous inputs are unchanged. The discrete inputs form a separate list: N_c (odd, 3 observed), the number of generations (3), the dimension of space (3), the gauge group; of these, anomaly cancellation restricts N_c to odd values and fixes nothing else.

## Limits

Anomaly cancellation is necessary for a consistent chiral gauge theory, not sufficient; the content is fixed apart from the optional neutrino singlet; only gauge anomalies and Witten's are checked; asymptotic freedom (N_f below 11 N_c / 2, from memory) is given as context, not as a constraint on N_c. The result is about this content (one generation of Q, u^c, d^c, L, e^c) and does not exclude other contents.

## Erratum (2026-12-07, after an external review; `experiments/2026-12-07-erratum115/`)

1. **Label.** In `colours115.py` the variable `yn` is the hypercharge of the left-handed conjugate field nu^c, and the print-out called it "nu_R charge". The physical right-handed neutrino has the opposite sign. The anomaly equations themselves were written correctly for left-handed fields.
2. **"B - L direction" was not derived there.** The script checked anomaly equations only. With the Higgs couplings imposed (Y_H = 1/2 so that Q = T3 + Y is unbroken; Yukawa terms for e, u, d and, in the second case, the neutrino), the solutions are: **without nu^c a single solution for each N_c** (the closed form, y_L = -1/2, y_Q = 1/(2 N_c); the u^c / d^c swapped solution is gone because the Yukawa terms distinguish them, and even N_c still solve the equations, Witten removes them); **with nu^c a one-parameter family for every N_c**, and for N_c = 3 it is y_Q = 1/6 + a/3, y_L = -1/2 - a, that is the Standard Model shifted by a times B - L. So the family is B - L only now that the Higgs couplings are imposed. What anomalies alone force is therefore weaker than the report said, and what the Higgs couplings add is the normalisation of the charge generator.
3. **The neutrality statement is narrower than the README said.** What holds: with Q = T3 + Y, a bound system of a baryon with (N_c + 1)/2 up quarks and the electron has charge N_c y_Q + y_L = 0 by the SU(2)^2 U(1) condition, for every odd N_c and every member of the B - L family. This fixes the charge of the system if it exists; it does not show that such an atom exists (G2 summed charges only). The charge of the **neutron** is not fixed: in the B - L family it is a, so deuterium is charged by a while hydrogen is not. Control cases (N_c = 3): standard assignment H 0, D 0; B - L admixture epsilon: H 0, D epsilon; hypothetical L_e - L_mu admixture epsilon: H epsilon, D epsilon (an arithmetic check, a model that conflicts with observed neutrino oscillations). In the literature, charge dequantisation by B - L and by lepton-family differences is discussed by Foot, Lew and Volkas and by Foot and Volkas (arXiv hep-ph/9209259, hep-ph/9808388, found by search; the argument was not read in full).
4. **Case N_c = 1** was given the G2 formulas although G1 derives a one-parameter family for it and there is no colour interaction: it is not a data point for G2.
5. **Generations.** The Witten condition counts doublets: with n_g identical generations it is n_g (N_c + 1) even; an even number of generations allows every N_c. The statement "odd N_c" holds for one generation and is not a statement about the observed three; local anomalies can also cancel between generations (L_e - L_mu).
6. **Iteration 114** substituted y_Q = 1/6 before solving, which drops the branch y_Q = y_L = y_e = 0, y_u = -y_d (it solves all four anomaly equations; checked in the erratum script). It is excluded by the electron Yukawa term, which needs y_L + y_e = Y_H = 1/2. The forced charges of iteration 114 therefore follow from the anomaly equations **and** the Higgs couplings, not from the anomaly equations alone.
7. The row "28 inputs" counts the particle-physics and gravity catalogue; 33 adds the cosmological inputs (iteration 116). README and checkpoint now say which.

Reading: the conclusions "the number of colours is not forced" and "the number of generations is not forced" stand; "anomaly cancellation forces exact neutrality of atoms" is withdrawn in that form and replaced by item 3.
