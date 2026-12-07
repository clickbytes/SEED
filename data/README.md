# Data

External data, one directory per source, kept exactly as retrieved.

| Directory | Contents | Source | Retrieved |
|---|---|---|---|
| `codata-2022/` | `allascii.txt`: the complete listing of the 2022 CODATA recommended values, 355 rows with standard uncertainties | https://physics.nist.gov/cuu/Constants/Table/allascii.txt | 2026-12-06 |
| `wikipedia/` | JSON of the wikitext of eight English Wikipedia "List of equations" pages (classical mechanics, electromagnetism, nuclear and particle physics, quantum mechanics, gravitation, fluid mechanics, optics, waves) | https://en.wikipedia.org/w/api.php?action=parse&prop=wikitext (text under CC BY-SA 4.0) | 2026-12-06 |
| `wikipedia-lagrangian/` | JSON of the wikitext of nine English Wikipedia pages on Lagrangian and Hamiltonian mechanics (Lagrangian mechanics, Noether's theorem, Hamiltonian mechanics, Euler-Lagrange equation, Kepler problem, simple harmonic motion, pendulum, double pendulum, calculus of variations) | https://en.wikipedia.org/w/api.php?action=parse&prop=wikitext (CC BY-SA 4.0) | 2026-12-06 |
| `feynman-units/` | `units.csv` (the authors' units for each variable of the Feynman equations: columns Variable, Units, m, s, kg, K, V), `FeynmanEquations.csv` and `BonusEquations.csv` of the `Feynman_with_units` dataset, from the repository github.com/jpbruneton/QDSR (path `Targets/Feynman_with_units/`, blob of commit 120156648f17...), retrieved 2026-12-06; the files are copies of the Udrescu-Tegmark release | https://github.com/jpbruneton/QDSR | 2026-12-06 |
| `pdg-2024/` | `values.md`: values read from the PDG 2024 electroweak and QCD reviews, with section numbers; the PDFs are not stored | https://pdg.lbl.gov (mirror ccwww.kek.jp/pdg/2024/reviews/) | 2026-12-06 |
| `cosmology/` | `values.md`: Planck 2018 densities and H0, the SPARC radial-acceleration scale, with the values used from memory flagged | arXiv:1807.06209, arXiv:1807.06211, arXiv:1609.05917 (search summaries) | 2026-12-07 |
| `qudt/` | `VOCAB_QUDT-QUANTITY-KINDS-ALL.ttl`: the QUDT quantity-kind vocabulary (1,242 quantity kinds with dimension vectors, 376 LaTeX definitions), CC BY 4.0, attribution QUDT.org; sha256 1e668e84f3ccc455277ad34f6793bedaf2cecd3db025dc309bba9dbfed8b9843 | https://raw.githubusercontent.com/qudt/qudt-public-repo/main/src/main/rdf/vocab/quantitykinds/VOCAB_QUDT-QUANTITY-KINDS-ALL.ttl | 2026-12-07 |
| `qudt/` (constants) | `VOCAB_QUDT-CONSTANTS.ttl`: the QUDT physical-constants vocabulary (331 constants, 330 linked to a quantity kind and so to a dimension vector); CC BY 4.0, attribution QUDT.org; sha256 cc57bf0c82df63a01f1a5ffcefb53d1436aac9eb18638e30c60ae7f09f0dc89e | https://raw.githubusercontent.com/qudt/qudt-public-repo/main/src/main/rdf/vocab/constants/VOCAB_QUDT-CONSTANTS.ttl | 2026-12-07 |
| `physics-formulae-patterns/` | `Wiki.csv` (41 expressions from Wikipedia's list of equations named after people), `Inflation.csv` (70 inflaton potentials from the Encyclopaedia Inflationaris), `Feynman.csv` (their copy of the 100 Feynman formulas, not used), `LICENSE` (CC0), `SHA256SUMS.txt` | https://github.com/andrei-const/physics-formulae-patterns, commit 2aa199b; corpora of Constantin, Bartlett, Desmond and Ferreira, arXiv 2408.11065 | 2026-12-07 |
| `odebench/` | `strogatz_equations.py` (ODEBench: 63 systems of ordinary differential equations, 23 of dimension 1, 28 of dimension 2, 10 of dimension 3, 2 of dimension 4, mostly from Strogatz's textbook, equations as strings with numeric parameter values; read as data with `ast`, never executed), `LICENSE.txt` (MIT), `SHA256SUMS.txt` | https://github.com/sdascoli/odeformer, file odeformer/odebench/strogatz_equations.py (branch main); d'Ascoli et al., arXiv 2310.05573 | 2026-12-07 |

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

## feynman/FeynmanEquations.csv

The 100 equations of the Feynman symbolic-regression set (Udrescu and Tegmark, arXiv:1905.11481), retrieved 2026-12-06 from the copy at huggingface.co/spaces/MilesCranmer/PySR (datasets/FeynmanEquations.csv, 9,433 bytes, sha256 starting 988dcad7497c0fcf). The authors' tarball with units (space.mit.edu) was not reachable; variable dimensions are assigned in `src/seed/feynman.py` and checked for homogeneity. Equations and their selection are the original authors'; dimensions are this repository's.

The 20 bonus formulas (Table VI of arXiv:1905.11481, read from ar5iv on 2026-12-06) are transcribed in `src/seed/feynman.py` (`BONUS`) by hand; Jackson's equations keep their Gaussian-unit form.
