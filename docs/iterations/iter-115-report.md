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
