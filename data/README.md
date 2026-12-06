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

## ionization/ionization-energies.json

First to k-th ionisation energies, Z = 1..104 as far as the page lists them, parsed from the `use` rows (kJ/mol) of the English Wikipedia page "Ionization energies of the elements (data page)" (wikitext fetched 2026-12-06). The page cites NIST and the CRC Handbook; this file is a **secondary source**. The iteration-5 values entered from memory agree to 0.026 eV for Z <= 36.

## quarks/quark-masses.json

Quark masses (MeV/c^2) from the property table of the English Wikipedia article "Quark" (wikitext fetched 2026-12-06), which reproduces the 2014 Particle Data Group review. **Secondary and old.** Mixed schemes (MSbar at 2 GeV / at m_c / at m_b; direct top mass). Replace with the current PDG tables, at a single scale, before any quantitative claim.

## xray/kalpha-energies.json

K-alpha1 and K-alpha2 energies (eV) and relative intensities for Z = 12..30 from the PyPI package `xraydb` 4.6.2 (Elam, Ravel, Sieber 2002 tables; energies originate in Deslattes et al. and NIST compilations), retrieved 2026-12-06 with `xraydb.xray_lines(symbol, "K")`. A secondary packaging of primary compilations; better than recalled values, not a primary reference.
