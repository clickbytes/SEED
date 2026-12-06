# Iteration 112 report (2026-12-07): how many dependency graphs are possible, and where does ours sit

Plan: [`iter-112.md`](iter-112.md) (counts, bases and the null written before the run). Script and outputs: `experiments/2026-12-07-iter112/counts112.py`, `output-iter112.txt`; side question: `mass_scales112.py`, `output-mass-scales.txt`. Probe 145. Data: the 59-node ledger of `src/seed/ledger.py` (my construction, not a census of physics).

## A. How many arrangements exist (exact counts, gate met)

Gate A: the recurrences equal a brute-force enumeration for n = 1 to 4 (1, 3, 25, 543 labelled DAGs; one-source 1, 2, 15, 316). Met (n = 5 was in the plan; the brute force stops at 4 because n = 5 needs 2^20 matrices in pure Python, which I did not run, so the gate is met for n up to 4).

| nodes | orderings n! | labelled DAGs | DAGs with exactly one source | share |
|---|---|---|---|---|
| 5 | 10^2.1 | 10^4.5 | 10^4.2 | 57.7% |
| 10 | 10^6.6 | 10^18.6 | 10^18.4 | 57.4% |
| 28 | 10^29.5 | 10^138.7 | 10^138.4 | 57.4% |
| 59 | 10^80.1 | 10^585.3 | 10^585.0 | 57.4% |

Plainly: the number of possible dependency structures among 28 independent numbers is about 10^139, so the question "which graph is real" cannot be answered by enumeration. A surprise I did not expect: 57% of all DAGs have exactly one source, so "one seed" is not an exotic structure among all possible ones. That statement is about the uniform space, which is dominated by dense graphs (about half of all possible edges); the observed graph has 55 edges among 1,431 possible pairs. A fairer size: graphs with the observed numbers of parents per node number about 10^81 (all edges, parents from any node) and 10^20 (only the five dynamical relations, parents from inputs). So the count says how large the space of alternatives is; it does not say nature chose a seed or did not.

## B. The choice of "seed numbers" is not unique (bases)

- Atomic block (11 quantities built from alpha and m_e with c, h, e fixed): **45 of the 55 pairs** are valid seeds. Any two non-parallel quantities (for example the Rydberg constant and the Bohr radius) determine all the others. The arrow "alpha, m_e → Rydberg" is therefore a convention, not a direction in nature.
- Electroweak and Yukawa block (24 quantities, 12 relations): **21,504** choices of 12 inputs if every relation can be inverted (= 512 free choices between a fermion mass and its Yukawa coupling, times 42). If M_Z and M_W are one-way (computed from their parents, never inputs) the count falls to **3,328**. Counts are stable across random seeds only at a determinant threshold of 1e-12; coarser thresholds lose bases to numerical noise (one seed at 1e-9 gives 3,327), so 1e-12 is the reported value.
- The count for the whole ledger was not done (the blocks share alpha, m_e and v_higgs, so they do not multiply). The registered fallback applies: blocks only.
- Consequence for the owner's question about direction: for relations that can be inverted, the direction of an arrow is chosen by us. A physical direction can only come from relations that cannot be inverted: many-to-one maps such as taking a limit (F006), running of a coupling from high to low energy, or coarse-graining. This is the point iteration 113 tests.

## C. Shape of the ledger graph against random graphs with the same numbers of parents (10,000 graphs each)

| reading | longest chain (obs / null mean) | max children of one node | top-5 share of edges | inputs feeding nothing |
|---|---|---|---|---|
| (a) all edges, registered null (parents from any node) | 2 / 6.6 | 11 / 3.8 | 62% / 27% | 16 / 9.9 |
| (b) relations only, registered null | 2 / 3.7 | 9 / 3.0 | 61% / 37% | 18 / 12.1 |
| (c) post hoc: all edges, parents from inputs only | 2 / 1.0 | 11 / 4.8 | 62% / 35% | 16 / 4.3 |
| (d) post hoc: relations only, inputs only | 2 / 1.0 | 9 / 3.3 | 61% / 41% | 18 / 9.0 |
| (e) post hoc: dynamical relations only (M_Z, M_W, g_e, m_p, m_n), inputs only | 2 / 1.0 | **3 / 2.5** | **52% / 47%** | 18 / 12.0 |

- **Registered gate (hubs above the 97.5th percentile in readings (a) and (b), dangling inputs above the null mean): met.** The deep-chain difference in (a) and (b) is partly an unfair comparison (the registered null lets parents be derived nodes, which makes deep chains), so (c) to (e) were added after seeing the first run and are labelled so.
- **The hubs are mostly bookkeeping.** alpha, m_e and v_higgs have many children because the atomic constants are defined from them and the Yukawa couplings rename the masses. Keeping only the five dynamical relations, the maximum number of children (3 against a null mean of 2.5, P = 0.47) and the top-5 share (52% against 47%, P = 0.25) are not above the random graphs. So this graph shows no hub structure that is not an artefact of how constants are defined.
- **18 of 28 inputs feed none of the five dynamical relations:** m_e, m_mu, m_tau, the four CKM numbers, m_H, theta_QCD, three neutrino masses, the four PMNS numbers, G and Lambda. These are the "strange constants". Part of the excess over the null (18 against 12.0) is only that m_p and m_n share the same seven parents. Inputs that nothing derives from and that derive from nothing are where the graph is silent, not necessarily where something is hidden.
- The shallow depth (2) is by construction: the ledger writes every derived node in terms of the inputs.

## What this iteration does not show

No evidence for or against a seed. No claim about scale transfer (iteration 113) or missing nodes (iteration 114). The graph is hand-built; node choice, relabelling nodes and definitions inflate degrees. The uniform DAG count is dominated by dense graphs.

## Owner's side question: is there a constant for the mass at which a black hole becomes a quasar?

No single constant marks a sharp mass; the transition is set by the feeding rate, not the mass. Numbers computed from CODATA constants (`mass_scales112.py`):
- The Eddington luminosity, the brightest steady glow a body of mass M can have, is L_Edd = 4 pi G M m_p c / sigma_T = 1.26e31 W per solar mass (1.26e38 erg/s). It is linear in M: 1.3e37 W for 1e6, 1.3e39 W for 1e8, 1.3e41 W for 1e10 solar masses. A quasar is a black hole fed fast enough to shine near that limit, so the threshold is an accretion rate, not a mass.
- The time for a feeding black hole to grow by a factor e, eps/(1-eps) sigma_T c / (4 pi G m_p), is 27 to 193 million years for radiative efficiencies 0.057 to 0.3 (50 Myr at 0.1), and it does not depend on the mass: it is built only from constants and an efficiency.
- A genuine mass scale built from constants is the Chandrasekhar-type scale m_Planck^3 / m_p^2 = 1.85 solar masses (the real limit is about 1.4), the lower edge of where collapse can form a black hole at all. An upper edge for a Sun-like star being torn apart before it is swallowed is the Hills mass, 1.1e8 solar masses; it depends on the star's density, so it is not a constant.
So there are mass scales made of constants, but none is the point where a black hole turns into a quasar. Those formulas are textbook (the numbers above were computed here from the constants; the physical interpretation is from memory and not checked against a source in this iteration).
