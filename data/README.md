# Data

External data, one directory per source, kept exactly as retrieved.

| Directory | Contents | Source | Retrieved |
|---|---|---|---|
| `codata-2022/` | `allascii.txt`: the complete listing of the 2022 CODATA recommended values, 355 rows with standard uncertainties | https://physics.nist.gov/cuu/Constants/Table/allascii.txt | 2026-12-06 |

Rules:

- Files here are inputs, never edited. Parse them; do not hand-copy from them.
- Scripts that read them live elsewhere and take the path as an argument.
- This is the sourced replacement for the placeholder values in
  `seed.symbols` (roadmap stage 3). The registry has not been migrated yet.
