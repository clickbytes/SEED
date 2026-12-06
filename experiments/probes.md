# Probe log

Every search for structure is recorded here before it is trusted. The number
of probes is the look-elsewhere correction for all of them: a p-value after
N probes must be read against N.

Format: id, rung of the hypothesis ladder, mode (explore / confirm), target,
search space, null, evidence budget, tries, best result, verdict.

| id | rung | mode | target | search space | null | budget (bits) | tries | best result | verdict |
|---|---|---|---|---|---|---:|---:|---|---|
| 001 | H4 | explore | 1/alpha = 137.035999177 | all expressions to 4 leaves over 1-9, pi, e; + - * / ^ | 4000 random numbers within +-20% | 32.6 | 16,251 (4 leaves) | 6+(5/e)^8, rel. error 3e-5, p = 0.76 | dead: chance level |
| 002 | H4 | explore | m_p/m_e = 1836.152673426 | same | same | 35.7 | 11,039 | 6*pi^5, error 1.9e-5, p = 0.44 (4 leaves), 0.009 at 3 leaves, 0.027 corrected for size choice | dead: 1-in-40 coincidence, now 1e6 sigma off |
| 003 | H3 | explore+confirm | Koide Q = 2/3 for e, mu, tau | one formula, one target value | log-uniform random triplets over the mass span | 13.9 (tau limited) | 1 | Q = 0.6666605 +- 0.0000068; single-formula chance 1.8e-5; ~2% if 1e3 formulas assumed | open; confirm-mode datum now exists: Belle II 1777.09 +- 0.14 MeV vs predicted 1776.97 (+0.9 sigma, prior-art.md); CODATA lists 1776.86 +- 0.12 (also consistent) |
| 004 | H4 | explore | nine charged-fermion masses as even ladder / geometric / integer powers of eps | three structured families | random ladders and mass sets | n/a | 3 | no structure; eps lattice matched by 45% of random sets | dead |
| 005 | H0 | explore | nine fermion masses vs log-uniform | KS test | log-uniform | n/a | 1 | KS 0.292, p 0.50 | consistent with random (weak, n = 9) |
| 006 | H4 | explore | leading-digit distribution of CODATA values | Benford vs uniform | Benford | n/a | 1 | chi2 12.9, p 0.11; stable under unit change | units artefact, not a seed |
| 007 | H3 | explore | three gauge couplings meeting | one-loop running, SM vs SUSY content | none (literature model) | n/a | 2 | spread 4.2 (SM), 1.2 (SUSY) | open: SUSY not observed |
| 008 | H3 | explore | sin^2(theta_W) from unification | one relation | measured value | n/a | 2 | -10.2% (SM), -0.1% (SUSY) | open |
| 009 | H3 | explore | M_W from alpha, G_F, M_Z | tree level, +running, +top | measured | n/a | 4 | +0.70%, -0.51%, +0.16%, -0.03% (literature) | established physics, not a discovery |
| 010 | H3 | explore | Cabibbo angle vs sqrt(m_d/m_s) | one relation | measured | ~4 | 1 | -0.3% within a ~5% uncertainty | open: uncertainty-limited |
| 011 | H1 | explore | cross-domain functional forms in the 50-equation corpus | power-law exponent classes; skeletons | none yet | n/a | 2 | 6 power-law classes (3 non-trivial), 1 skeleton class | open: rerun on the grown corpus |
| 012 | baseline | explore | share of corpus fixed by units | Buckingham rank per equation | none | n/a | 1 | 31/50 = 62% | baseline |
| 013 | H1 | explore | cross-domain forms in the 166-equation corpus | power-law exponent classes, tree skeletons, recurring inner sums | none | n/a | 3 families | 25 cross-domain classes, 9 beyond proportionality; all attributed by hand to known principles (docs/verdicts.md) | not supported |
| 014 | baseline | explore | share of 166 equations fixed by units | Buckingham rank | none | n/a | 1 | 102/166 = 61% fixed, 18% power, 20% function; 36 distinct pure numbers, none measured | stop rule for formula-level ZIP triggered in spirit |
| 015 | baseline | explore | compression of Xi_g and v/c on 166 equations | structural substitution | none | n/a | 2 | K = 0.2% and 1.4% with definition charged | level-I only; negligible |
| 016 | H3 | explore | independent inputs and verified relations | ledger of 59 nodes | none | n/a | 1 | 26 roots; 12 relations, 9 relabellings, 6 definitions; with three hypotheses 23 | open, small |
| 017 | H4 | replay | probes 001 and 002 through the packaged meter | same grammar and nulls, seed 20261206 | same | 32.6, 35.7 | same | 1/alpha corrected p 0.551; m_p/m_e 0.025 | reproduces the prototype; not an independent probe |

Sources: `experiments/2026-12-06-baseline/` and
`experiments/2026-12-06-directions/` (numbers are copied from the output files
there, which are the record).
