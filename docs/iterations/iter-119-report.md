# Iteration 119 report (2026-12-07): the flavour sector, Koide-type relations with the look-elsewhere built in

Plan: [`iter-119.md`](iter-119.md) (statistics, null, gates and expectations written before the run). Scripts and outputs: `experiments/2026-12-07-iter119/flavour119.py` (`output-iter119.txt`) and, added after seeing the result, `posthoc119.py` (`output-posthoc119.txt`). Probe 152. Masses: leptons from CODATA 2022, quarks from `src/seed/ledger.py` with their stated uncertainties (3 to 8% for the light quarks); sin(theta_C) = 0.2250 from memory.

## Registered results

| statistic | observed | null (2,000 log-uniform sets) | gate | verdict |
|---|---|---|---|---|
| S1: triples within 2 sigma of Q = 2/3 | 4 of 84 | mean 2.2, 97.5th percentile 7 | above 97.5th | **not met** (share of null at least as large: 0.23) |
| S2: best z over 84 triples | 0.99 (e, mu, tau) | median 0.78, 2.5th percentile 0.03 | below 2.5th | **not met** (share 0.57) |
| S3: Cabibbo, (d, s) deviation of sqrt(m_d/m_s) = 0.2236 from 0.2250 | 0.0062, the closest of all 72 pairs | median 0.041, 2.5th percentile 0.0018 | below 2.5th | **not met** |

My written expectation was that E2 would be met because of the lepton triple; **that was wrong**, and the reason is the design of S2: a best z over 84 triples with large uncertainties is small in any random set (median 0.78), so it does not see what is remarkable about the leptons, which is that their uncertainty is tiny. S2 was badly chosen; it is reported as registered and replaced by a post hoc statistic below. Expectations for E1 and E3 (not met) held.

## Post hoc statistic (added after seeing the result, labelled so)

The look-elsewhere on the absolute distance |Q - 2/3|, the smallest over the 84 triples, with the same null (20,000 sets):

| triple | |Q - 2/3| | share of null sets with some triple at least as close |
|---|---|---|
| e, mu, tau | 6.2e-6 | **0.0014** |
| c, b, t (closest quark triple) | 2.8e-3 | 0.42 |
| tau, u, s (next) | 7.2e-3 | not computed (larger than the c, b, t value) |
| Cabibbo pair (d, s), deviation 0.62% | | **0.10** (closest pair of 72) |

## Reading

- **The lepton relation survives a look-elsewhere over all 84 triples of the nine masses:** a set of nine random masses has a triple as close as the leptons' with probability 0.14% (iteration 12 found 0.19% for a family of six forms). This is a post hoc statistic, so the number carries the weight of a registered gate only after a second look; it agrees with the earlier registered 0.19%.
- **No quark triple is remarkable.** The heavy-quark triple (c, b, t), 0.4% from 2/3 and often quoted, is within 2.6 sigma of its own uncertainty and 42% of random mass sets contain a triple as close. No triple beyond the leptons stands out; this adds the whole nine-mass set to the earlier result for quark triples (iteration 13).
- **The Cabibbo relation sin(theta_C) = sqrt(m_d / m_s) is the closest of 72 pairs** (0.6%) but 10% of random mass sets have a pair as close, so it is not distinguishable from chance with this null (it needs the 2.5th percentile, 0.18%). It remains an unexplained near-coincidence of the kind that four-leaf formulas reach.
- **For the flavour sector:** one relation of 84 triples and 72 pairs stands out beyond a look-elsewhere control, the lepton Koide relation, and it has no mechanism and no second example. By rule 16 of `methodology.md` it needs a source outside the run (a quark triple measured to sub-percent precision would be one; none exists, since quark masses are known to 1 to 8% except the top).
- **Status of P6** (flavour pattern from a symmetry breaking): unchanged; this test finds no pattern beyond the one known.

## Limits

Quark masses are scheme and scale dependent; the null is log-uniform; the Monte Carlo for sigma_Q used 400 draws per triple (the z values move by about 0.1 between calls, e.g. 0.85 and 0.99 for the leptons, which does not change a verdict); the post hoc statistic was chosen after the result; sin(theta_C) is from memory.
