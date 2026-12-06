# Iteration 3 report (2026-12-06)

Plan: [`iter-03.md`](iter-03.md). Output: `experiments/2026-12-06-iter3/output-iter3.txt`. Probes 032-035.

| Node | Result | Gate |
|---|---|---|
| 3N1 leak-free nuclei | gap >= c x median gap, no k: exact set at 0 of 3,111 grid points for c = 2, 3, 4. Best at c = 3: {2, 8, 20, 28, 50, 82} (misses 126); at c = 2 it adds 40 | **fail** |
| 3N2 configurations | 34/36 Madelung configurations match experiment (Cr, Cu differ). The exceptions were entered by hand, so this is bookkeeping, **not a test** | n/a |
| 3N3 exponent null | random dimensionally consistent monomials from the registry: 92.3% integer or half-integer exponents, 34.7% exactly +-1. Corpus: 98.5% and 71.6% | reported |
| 3N4 diatomics Li2..Ne2 | 8/8 bond orders and magnetism (B2 and O2 paramagnetic); pi-before-sigma for Z <= 7 is an input from spectroscopy | pass, with the input flagged |

## Reading

- **The 2B2 pass did not survive removing the leak.** Without telling the rule
  that there are seven closures, a two-parameter oscillator family never gives
  exactly the real set under any of three thresholds. The best settings
  recover six of seven or add a spurious 40. So nuclear magic numbers are
  **not** reproduced by composition-from-levels in this family; the iter-2
  pass is withdrawn to "possible only with the answer's count supplied". A
  realistic well (finite depth, Woods-Saxon) is the next candidate, not a
  tuned HO.
- **Integer exponents are mostly dimensional structure.** A null made only of
  random dimensionally consistent monomials already gives 92% integer or
  half-integer exponents, so the corpus value of 98.5% is a small excess, not
  a finding about physics. The excess in exponents equal to +-1 (72% against
  35%) is larger, but the comparison is not like for like (corpus forms are
  normalised by the equation's own left side, the null by one random symbol).
  Caveat recorded, no conclusion drawn. This reduces the weight of the
  iter-2 exponent-vocabulary observation to almost nothing.
- **Molecules work as far as one input allows.** The orbital filling
  reproduces all eight diatomics, but only because the sigma/pi order change
  at N2 was supplied. Counting it, the operator has one external bit and
  gets 8 outcomes; with 16 combinations of (bond order, magnetism) the chance
  of 8/8 guessing is tiny, but the bit is the whole content of the
  "anomaly", so there is no new structure here.
- **Atoms, molecules: same kind of operator**: fill levels in a given order,
  read off unpaired electrons. It succeeds wherever the level order is
  known. The question for ATLAS is therefore where the level order comes from,
  and that is the part that is not composed.

## Verdict impact

H1 further weakened (exponent vocabulary explained by dimensional structure).
ATLAS: filling operators are correct but their order is the input; nuclei fail
leak-free. No change to H4.

## Next

```mermaid
graph TD
  I3([iter 3 done]) --> Q1[4Q1 level order as the object: can the Madelung order be recovered from hydrogenic + screening with one parameter?]
  I3 --> Q2[4Q2 nuclei with a Woods-Saxon well, count k not given]
  I3 --> Q3[4Q3 like-for-like exponent comparison: normalise both sides alike]
  I3 --> Q4[4Q4 negative-result registry: one table of everything that failed]
  Q1 --> G{reproduces order for Z<=36}
  Q2 --> G
  Q3 --> R4[iteration 4 report, PR]
  Q4 --> R4
  G --> R4
```
