# Iteration 25 report (2026-12-06)

No new experiment; this iteration propagates the iteration-24 correction and makes the control permanent.

- `analogy.shuffled_cross_domain_counts` and `seed analogy --shuffle N` added; test `test_cross_domain_count_is_not_above_its_shuffled_null` pins the finding (shuffled labels reach the real count more than 5% of the time).
- Pointers added in `verdicts.md` (H1 row), `directions.md` and `README.md`; `CHANGELOG.md` has an "Unreleased" section for iterations 21-25.
- Smoke: `seed analogy --shuffle 30` prints 25.0 mean cross-domain classes with 67% of shuffles reaching the real count.

## Next (open, for the next session or the owner)

```mermaid
graph TD
  I25([iter 25]) --> N1[26N1 per-class shuffle p-values: which classes are domain-concentrated beyond chance]
  I25 --> N2[27N2 domain-balanced corpus: equal numbers per domain, rerun the two analogy statistics]
  I25 --> N3[28N3 primary data: K-alpha tables, PDG quark masses at one scale, NIST ionisation]
  I25 --> N4[29N4 operator corpus pilot (D11), only after the owner confirms the direction]
  N1 --> N2
  N3 --> N5[30N5 rerun Moseley profile and quark Koide with sourced data]
  N4 --> D{owner decisions 1-3}
  N5 --> D
  N2 --> D
```
