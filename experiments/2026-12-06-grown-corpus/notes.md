# 2026-12-06 - the grown corpus (plan nodes P5, P6)

**Question.** Does anything about determinacy, analogy or compression change
when the corpus grows from 50 to 166 equations? Pre-declared stop rule
(`research-strategy.md` §7): if the share fixed by units drops well below
60%, ZIP has room; if the residue stays elementary numbers, ZIP at formula
level is finished.

**Method.** `seed.corpus.extended` (table-driven, 116 new entries across
mechanics, fluids, waves, electromagnetism, thermodynamics, quantum, nuclear,
astrophysics, cosmology, relativity). Every entry passes the dimension, regime
and source checks. Then the packaged tools: `seed determinacy`, `seed analogy`,
`seed mine`, `seed rewrite`, `seed meter`, `seed ledger`.

**Outputs.** `output-*.txt` in this directory are the raw command output.

**Results** (interpretation in `docs/verdicts.md`).

| Measure | 50 | 166 |
|---|---:|---:|
| fixed by units, one number | 62% | 61% |
| power law | 22% | 18% |
| genuine function | 16% | 20% |
| distinct pure numbers | 15 | 36 |
| K, `Xi_g` | 0.6% | 0.2% |
| K, `v/c` | 1.2% | 1.4% |
| cross-domain analogy classes | 7 | 25 |
| ... beyond plain proportionality | 3 | 9 |
| same-symbol cross-domain shapes (`seed mine`) | 0 | 3 (v/c, c²/(GM), 1/(Gρ), ...; mostly definitions or shared constants) |

The meter, replayed through the package, matches the prototype: 1/α
corrected p = 0.551, m_p/m_e 0.025. Ledger: 26 Standard Model inputs, 12
derived nodes with checkable relations, 23 inputs if the three hypotheses held.

**Caveats.** The corpus was written by one author and leans to textbook
closed forms, where units do the most work. The 116 new entries cite
"standard textbook result" only. The attribution of analogy classes to known
principles is by hand. The determinacy "function" class is defined by
non-monomial form, which counts `1 - T_c/T_h` (Carnot) next to Lorentz factors.

**What would change the conclusion.** An analogy class no known principle
accounts for; a corpus selected independently of me in which the units share
falls well below 60%; or an operator-level corpus (D11) that shows structure
the formula level cannot.
