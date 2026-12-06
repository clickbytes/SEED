# Iteration 13 report (2026-12-06)

Plan: [`iter-13.md`](iter-13.md). Output: `experiments/2026-12-06-iter13/output-iter13.txt`. Probe 058. Data: `data/quarks/quark-masses.json` (**secondary and old**: the 2014 PDG values as reproduced by Wikipedia, mixed mass schemes).

| triple | Q | sigma_Q | (Q - 2/3) / sigma | chance of passing at that precision (amended, F = 10) |
|---|---:|---:|---:|---:|
| u, c, t | 0.8487 | 0.0014 | +127 | 1.0% |
| d, s, b | 0.7293 | 0.0044 | +14 | 5.3% |
| **c, b, t** | **0.6696** | **0.0011** | **+2.7** | **1.3%** |
| s, c, b | 0.4578 | 0.0020 | -105 | 1.3% |

## Reading

- Three of the four triples are far from 2/3. The heavy triple (c, b, t) lies within 2.7 sigma, inside the registered 3-sigma pass band. By the registered rule it passes.
- **The registered "chance of passing" definition was wrong** (it conditioned on the observed masses and returned 55.6% for (c, b, t), saying nothing). It is reported in the output file as registered and replaced by an amended definition: random triples with every mass log-uniform within a factor F of its central value. Under it the chance of landing in the 3-sigma band around 2/3 is 1.3% (F = 10) to 2.7% (F = 3) for (c, b, t). With four triples tested, a lucky pass has probability about 5% to 11%: **not evidence**.
- It is not safe even as a curiosity: the three masses are in three different schemes (MSbar at m_c, MSbar at m_b, direct top mass), and the Q value changes with the renormalisation scale because the masses run by different amounts. A same-scale test needs sourced running masses at one scale; the old table here cannot supply them. The comparison with charged leptons (whose masses do not run in this sense, precision 1e-5) is therefore apples to oranges.
- The Koide relation for charged leptons keeps its place as the one survivor of the numerology program, and has no confirmation from a second independent triple.

## Next

```mermaid
graph TD
  I13([iter 13 done]) --> A1[14A1 source current PDG quark masses and running at one scale: obtain machine-readable file]
  I13 --> A2[14A2 hold the cbt result as exploratory; pre-register the same-scale test with a stated tolerance]
  I13 --> A3[14A3 clean up: CLI entry point to rerun every experiment, one command]
  I13 --> A4[14A4 owner checkpoint: decisions to take, state of repository, what to stop]
  A1 --> A2
  A2 --> G{same-scale cbt within 3 sigma}
  A3 --> R14[iteration 14 report, PR]
  A4 --> R14
  G --> R14
```
