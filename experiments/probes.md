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
| 018 | control | explore | Balmer lines, 1/lambda for n = 3..6 | shapes over n, 1-4, + - * / ^, <= 5 leaves, scale fit (136,758 shapes) | jitter +-50%, 500 nulls | n/a | 136,758 | 1 - 4/n^2, deviation 5e-6, p = 0.002 | pass: instrument recovers a known law |
| 019 | control | explore | baryon mass relations (decuplet, octet) | integer coefficients |c| <= 3 (1120 vectors) | random mass sets, 2000 | n/a | 1120 each | residuals 3.3e-4 and 5.6e-4, p = 0.41 and 0.57 | blind search cannot see the real 0.5% relations |
| 020 | control | explore | planted laws, noise 1e-4..5e-2 | same shapes, 12 planted x 4 noise levels | jitter nulls | n/a | 48 searches | recall 100/75/42/0%, detection 100/100/100/50%; false alarms 0/40 unordered, 3/40 monotone | P3 fail (recall 75% < 80%, false alarms 7.5% > 5%) |
| 021 | control | post hoc | probe 020 with smoothness-matched null | as 020 | monotone junk for monotone data | n/a | 130 searches | false alarms 0/40 and 0/40; recall unchanged 75% (near-ties) | false-alarm defect fixed; recall limit is identifiability |
| 022 | control | explore | Titius-Bode, Venus..Uranus, held out Neptune | affine fit, <= 4 leaves (5,061 shapes) | jitter, 300 | n/a | 5,061 | residual 2.7%, p = 0.003; Neptune error 26% | in-sample p calls a failed law a law |
| 023 | H1 | explore | train vs held-out split of the 166 equations | frozen v1 split | none | n/a | 1 | fixed 64% vs 57%; 5 of 8 held-out cross-domain classes seen in train | consistent |
| 024 | audit | explore | internal consistency of corpus entries | 24 symbolic derivations of entries from other entries | none | n/a | 24 | 0 inconsistencies | corpus factors consistent where tested; not an external audit |
| 025 | ATLAS | explore | magic numbers from HO + spin-orbit + l^2 | (kappa, mu) plane, 61 x 51 points, gap threshold fixed at 0.5 beforehand | n/a | n/a | 3,111 per gap, 4 gaps | all seven in 0% of the plane at gap 0.5; 0.13% at gap 0.3 | nuclei fail |
| 026 | ATLAS | explore | noble-gas closures from Madelung order | zero parameters | n/a | n/a | 1 | 2, 10, 18, 36, 54, 86, 118: all seven | atoms pass |
| 027 | H1 | explore | analogy engine on chemistry, biology, economics (31 equations) | same engine | none | n/a | 3 families | fixed-by-units 19% (physics 61%); 5 cross-domain classes; 1 shared power-law class | physics is special in how much units do; sample small |
| 028 | control | confirm-ish | tie-aware recall of planted laws (metric chosen after P3 failure) | same 12 shapes, matched null, hit if error <= 1.5 x winner | monotone junk, 100 | n/a | 48 + 40 searches | recall 100/100/83/50%, false alarms 0/40 | pass at noise <= 1e-3; band grows to 47 shapes at 5e-2 |
| 029 | ATLAS | explore | ground-state multiplicity Z=1..36 | Madelung order + Hund, no parameters | n/a | n/a | 1 | 35/36; Cr wrong | pass; Cu right for the wrong reason |
| 030 | ATLAS | explore | nuclear closures v2: 7 largest gaps | (kappa, mu) grid, 3,111 points, no threshold | n/a | n/a | 3,111 | 19 points (0.61%) give exactly the real seven | weak pass: k = 7 leaks the target |
| 031 | H1 | explore | exponent vocabulary of power-law forms | all exponents of the 166-equation corpus and 31-equation null corpus | uniform multiples of 1/6 | uniform draw | 1 | 98.5% integer/half-integer; exponent 1 is 59% | description only; null is naive |
| 032 | ATLAS | explore | nuclear closures without k | gap >= c x median gap, c = 2/3/4 pre-registered 3; (kappa, mu) grid | n/a | n/a | 3 x 3,111 | exact set at 0 points; best c = 3 gives 6 of 7 | fail; withdraws the 2B2 pass |
| 033 | ATLAS | explore | Madelung configurations vs experiment | Z <= 36 | n/a | n/a | 1 | 34/36 (Cr, Cu), exceptions entered by hand | bookkeeping, not a test |
| 034 | H1 | explore | exponent vocabulary vs dimensional-structure null | 5,172 random consistent monomials | registry subsets | random | 1 | null 92.3% integer/half-integer, corpus 98.5%; +-1: 35% vs 72% (not like for like) | vocabulary is mostly dimensional structure |
| 035 | ATLAS | explore | diatomics Li2..Ne2 bond order and magnetism | MO filling, pi-before-sigma for Z <= 7 as input | n/a | n/a | 8 | 8/8 | pass, one external input |
| 036 | ATLAS | explore | subshell order from n + alpha*l | alpha scan on [0, 2], 2001 points | n/a | n/a | 2001 | exact Madelung order for alpha in (2/3, 1) | order is a one-parameter family; explanatory, not predictive |
| 037 | ATLAS | explore | Woods-Saxon closures, A = 208, relative gap | C scanned 0..40 (41 points), literature V0, r0, a | n/a | n/a | 41 | no exact set; best 6 of 7 at C = 33 (28 missing) | fail |
| 038 | H1 | explore | exponent null with matched count | 3,000 random dimensional monomials | registry subsets | random | 1 | corpus 98.5%/72% vs null 93.8%/40% (integer-or-half / +-1) | small excess; +-1 residue unexplained |
| 039 | ATLAS | explore | first-ionisation-energy drops, Z = 1..36, from the filling operator | no parameters; rule fixed before the run | random drops, same rate, 20,000 | n/a | 35 | 26/35 (74%), baseline 52% (95th pct 66%); post hoc variant 86% | fail the 85% gate; above chance; IE values from memory, unverified |
| 040 | ATLAS | explore | Woods-Saxon, 3 scanned parameters | r0 x a x C = 189 points, relative gap 3 x median | n/a | n/a | 189 | no exact set; best six of seven (28 missing) | fail |
| 041 | ATLAS | confirm | frozen ionisation-drop rule on Z = 37..54 | rule frozen from iter 5, applied unchanged | random drops, same rate | n/a | 18 | 14/18 = 78%, baseline 95th pct 83% | fail |
| 042 | ATLAS | explore | same rule, Z <= 36, from the sourced table | fitted region, for reference | random drops | n/a | 35 | 30/35 = 86% | reference only |
| 043 | ATLAS | explore | second ionisation energy, drops predicted from the ion's electron count | frozen rule | random drops | n/a | 33 | 27/33 = 82%, baseline 95th pct 70% | pass, partially dependent |
| 044 | ATLAS | explore | Slater-rule magnitudes of IE1, Z = 1..54 | textbook Slater constants, no fitted parameters; as registered and amended | n/a | n/a | 2 | Spearman 0.69 (registered) / 0.85 (amended, post hoc); median error 308% / 99% | fail; plan error found by absurd output |
| 045 | ATLAS | explore | pooled sign test of IE_k, k = 1..6, Z <= 54 | frozen iter-6 rule on the ion's electron count | random drops, 5,000 | n/a | 268 | 79%, baseline 95th pct 63% | fail by 1 point; far above chance |
| 046 | ATLAS | explore | d-block configuration exceptions | 8 literature exceptions | n/a | n/a | 8 | 5 of 8 reach half-filled or filled d | description |
| 047 | ATLAS | confirm | frozen ionisation-drop rule on Z = 54..85 | iter-6 rule unchanged | random drops, 20,000 | n/a | 32 | 22/32 = 69%, baseline 95th pct 75% | fail; lanthanide and 5d errors |
| 048 | meter | explore | recall curve of the numerology meter | 20 planted 3-leaf values x 5 measurement errors; 40 random targets | 1,000 nulls per target | n/a | 300 calibrations | detection 0/5/25/70/100% at u = 1e-2..1e-6; false alarms 5% | meter blind above ~1e-5 |
| 049 | H1 | explore | exponent shares, each distinct vector once | 37 vectors | iter-4 matched null | n/a | 1 | +-1 51%, integer/half-integer 95% | excess shrinks, residue ~10 points |
| 050 | H3 | explore | numerology meter on 28 dimensionless CODATA 2022 ratios | 4 leaves, 194,650 values near targets | calibrated nulls, 1,000 each | uniform +-20% in log | 28 | 4 of 22 precise targets have corrected p < 0.05 (expected ~1); all four are 10 to 1e6 sigma off; no match within uncertainty | negative; predicted <= 5% hits violated (18%); near-integer defect of the null recorded |
| 051 | H3 | confirm | meter v2 (near-integer matched null, sigma rule) on 22 precise CODATA ratios | 4 leaves, 171,532 values near targets | 1,000 nulls, integer-matched | matched | 22 | near-integer hits vanish (p 0.004 -> 1.0); two nominal hits (0.031, 0.021) both 1e1+ sigma off; none within 3 sigma | prediction confirmed; negative |
| 052 | H3 | explore | pairwise products/quotients/squares of six precise constants | same | same | matched | 28 | 0 with p < 0.05, 0 within 3 sigma | negative |
| 053 | meter | explore | recall of planted 4-leaf formulas (corrected meter) | 20 plants x 4 precisions, 1,000 nulls | integer-matched | matched | 80 + 40 | detection 10/55/95/95% at u = 1e-4/1e-6/1e-8/1e-10; false alarms 5% | iter 9-10 negatives informative at <= 1e-8 |
| 054 | H3 | explore | erratum: iter 10 rerun with the repaired meter | as probe 051-052 | integer-matched (absolute 0.02) | matched | 50 | 3/22 and 2/28 nominal hits, 0 within 3 sigma; near-simple-fraction artefact (7.8) noted | supersedes the iter-10 counts |
| 055 | H3 | confirm | Koide relation Q = 2/3 for e, mu, tau, CODATA 2022 | registered hypothesis, uncertainties propagated | n/a | n/a | 1 | Q = 0.66666056 +- 6.6e-6, -0.92 sigma; m_tau predicted 1776.969 vs 1776.861 MeV | pass; look-elsewhere unquantified |
| 056 | H3 | explore | fraction-matched null on 47 targets (22 precise ratios + 25 pairwise forms) | 4 leaves | integer- and fraction-matched | matched | 47 | nominal hits plain 6, integer 5, fraction 3 (chance ~2.4); 39/5 artefact removed | prediction confirmed |
| 057 | H3 | explore | look-elsewhere of the Koide relation within a six-member family | 200,000 random lepton-like triples, fractions q <= 9 | random triples | log-uniform masses | 200,000 | chance share 0.19% (tol 9.2e-6), 0.58% (tol 3e-5) | family and tolerance chosen knowing the answer; a bound, not a test |
| 058 | H3 | explore | Koide-type Q for four quark triples | registered 2/3, 3 sigma, 2014 PDG values, mixed schemes | random triples within a factor F of the central masses | log-uniform | 4 | uct, dsb, scb far from 2/3 (14 to 127 sigma); cbt 0.6696 +- 0.0011, 2.7 sigma; chance of passing 1.3-2.7%, four triples tested | not evidence; registered power definition was wrong and is replaced openly |
| 059 | control | explore | Kepler's third law from planetary data | shapes over a (<= 5 leaves, 87,964), scale fit; Neptune held out | monotone matched, 300 | n/a | 87,964 | n^(3/2), 0.10%, p = 0.0033; Neptune 0.06% | pass, meaningful |
| 060 | control | explore | Moseley's law from K-alpha energies (values recalled, unsourced) | shapes over Z = 12..30 (91,234) | monotone matched, 300 | n/a | 91,234 | winner 4 + n^3/(n+3), 0.19% max deviation; (Z-1)^2 gives 1.03% | gate passed but winner is an interpolant: gate design failure |
| 061 | control | explore | MDL ranking (bits = P log2 rms + 4(2L-1)) on Balmer, Kepler, Moseley | all shapes <= 5 leaves | n/a | n/a | 3 data sets | textbook ranks 1 for Balmer and Kepler (margins 35 and 40 bits); Moseley: textbook rank 7, winner n^(2-1/n) | exact laws win; approximate laws need a shifted grammar |
| 062 | control | explore | free-shift power law (Z - s)^p on Moseley and Kepler | grid s, p; A solved | n/a | n/a | grid 300 x 200 | Moseley s = 0.31, p = 2.07, rms 0.02% (p = 2: s = 0.93, rms 0.25%); Kepler s = 0, p = 1.5 | Moseley gate failed: s and p degenerate; Kepler pass |

Sources: `experiments/2026-12-06-baseline/` and
`experiments/2026-12-06-directions/` (numbers are copied from the output files
there, which are the record).
