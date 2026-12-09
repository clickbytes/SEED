# Credits

This project is in the public domain (CC0 1.0, see [`LICENSE`](LICENSE)). It stands on the work of others, listed here with the licence under which their material is used. Their material is **not** in the public domain: it keeps its own licence, and the files that hold it are marked in [`REUSE.toml`](REUSE.toml).

## Material held in this repository

| Who | What | Where in this repository | Licence |
|---|---|---|---|
| Wikipedia contributors (page histories in `data/README.md`) | wikitext of 8 "List of equations" pages and 9 Lagrangian-mechanics pages; ionisation energies and quark masses parsed from Wikipedia pages | `data/wikipedia/`, `data/wikipedia-lagrangian/`, `data/ionization/`, `data/quarks/` | CC BY-SA 4.0 |
| Udrescu and Tegmark (2019), via jpbruneton/QDSR and a PySR copy | the AI Feynman equations, the authors' units table and the bonus equations | `data/feynman/`, `data/feynman-units/` | licence not verified (MIT per the source; no copyright line recorded) |
| Constantin, Bartlett, Desmond and Ferreira (2024), andrei-const/physics-formulae-patterns | expressions from Wikipedia's list of equations named after people, inflaton potentials, the Feynman formulas (not used) | `data/physics-formulae-patterns/` | CC0 1.0 (its own `LICENSE`) |
| d'Ascoli et al. (2023), ODEBench | 63 ordinary differential equations, read as data and never executed | `data/odebench/` | MIT (its own `LICENSE.txt`, copyright Stéphane d'Ascoli 2023) |
| QUDT.org | the quantity-kind and physical-constant vocabularies in Turtle | `data/qudt/` | CC BY 4.0 |
| NIST, CODATA recommended values 2022 | the complete listing of the 2022 values | `data/codata-2022/` | LicenseRef-NIST-public-data (NIST public data terms; not checked against a licence text) |
| xraydb package (Elam, Ravel and Sieber 2002 tables) | K-alpha energies and intensities | `data/xray/` | licence not verified |

## Works this project builds on (cited, not copied)

- Wikipedia contributors, the page histories of the pages named in `data/README.md` (CC BY-SA 4.0).
- Silviu-Marian Udrescu and Max Tegmark (2019), *AI Feynman: a Physics-Inspired Method for Symbolic Regression*, arXiv:1905.11481. The dataset is also in the repository jpbruneton/QDSR (https://github.com/jpbruneton/QDSR) and in a copy in PySR.
- Constantin, Bartlett, Desmond and Ferreira (2024), arXiv:2408.11065; corpora at https://github.com/andrei-const/physics-formulae-patterns (CC0).
- Stéphane d'Ascoli et al. (2023), ODEBench, arXiv:2310.05573; code at https://github.com/sdascoli/odeformer.
- QUDT.org, the QUDT vocabularies, https://qudt.org (CC BY 4.0).
- NIST, CODATA recommended values of the fundamental physical constants, 2022, https://physics.nist.gov/cuu/Constants/.
- Elam, Ravel and Sieber (2002), X-ray data tables, as packaged in the xraydb PyPI package.
- C. D. Froggatt and H. B. Nielsen (1995), *Standard Model Criticality Prediction: Top mass 173 +/- 5 GeV and Higgs mass 135 +/- 9 GeV* (the multiple-point principle), arXiv:hep-ph/9511371.
- M. Shaposhnikov and C. Wetterich (2009), *Asymptotic safety of gravity and the Higgs boson mass*, arXiv:0912.0208.
- F. Bezrukov and M. Shaposhnikov (2008), *The Standard Model Higgs boson as the inflaton*, arXiv:0710.3755.
- D. Buttazzo, G. Degrassi, P. P. Giardino, G. F. Giudice, F. Sala, A. Salvio and A. Strumia (2013), *Investigating the near-criticality of the Higgs boson*, arXiv:1307.3536.
- T. Amir, M. Lemeshko and T. Tokieda (2016), *Surprises in numerical expressions of physical constants*, arXiv:1603.00299 (prior art; see `docs/prior-art.md`).
- P. Marquard, A. V. Smirnov, V. A. Smirnov and M. Steinhauser (2015), *Quark mass relations to four-loop order*, arXiv:1502.01030.
- Planck Collaboration (2018), arXiv:1807.06209 and arXiv:1807.06211; McGaugh, Lelli and Schombert (2016), arXiv:1609.05917 (values in `data/cosmology/`).
- The Particle Data Group, 2024 review values in `data/pdg-2024/` (section numbers given there).
- The other works cited in the project's records, about 400 people and 170 works with authors, are listed in [`CONTRIBUTORS.md`](CONTRIBUTORS.md), generated from the source records.
