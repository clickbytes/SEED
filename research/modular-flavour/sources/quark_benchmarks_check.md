# Independent check of sources/quark_benchmarks.md

Method: downloaded arXiv:2409.15823 and arXiv:2012.13390 (PDFs) into /tmp/claude-1000/s/863136150263/scratchpad/qb2/, extracted with pdftotext -layout, and checked each value against 130 dpi page renders (pdftoppm). PDF page numbers below are PDF indices. The source file was read only after the paper values were extracted, and each value was compared field by field.

Result: 37 MATCH, 0 MISMATCH, 0 NOT FOUND (file-coverage sense: every requested paper field appears in the file).

## Model A: arXiv:2409.15823 (Ding, Lisi, Marrone)

| Field (paper location) | Paper value | File | Verdict |
|---|---|---|---|
| Table 2 caption (PDF p.10) | GUT scale, tan beta = 5, M_SUSY = 10 TeV | same | MATCH (2 items) |
| Table 2: m_t | 89.213 +- 2.219 GeV | 89.213 +- 2.219 | MATCH |
| Table 2: m_u/m_c | 0.00193 +- 0.00060 | same | MATCH |
| Table 2: m_c/m_t | 0.00280 +- 0.00012 | same | MATCH |
| Table 2: m_b | 0.965 +- 0.011 GeV | same | MATCH |
| Table 2: m_d/m_s | 0.0505 +- 0.0062 | same | MATCH |
| Table 2: m_s/m_b | 0.0182 +- 0.0010 | same | MATCH |
| Table 2: theta12^q | 0.2274 +- 0.0007 | same | MATCH |
| Table 2: theta13^q | 0.00349 +- 0.00013 | same | MATCH |
| Table 2: theta23^q | 0.0400 +- 0.0006 | same | MATCH |
| Table 2: delta_CP^q | 69.21 +- 3.11 deg | same | MATCH |
| Eq. (3.6): m_tau | 1.293 +- 0.007 GeV | same | MATCH |
| Eq. (3.6): r_emu = m_e/m_mu | 0.00474 +- 0.00004 | same | MATCH |
| Eq. (3.6): r_mutau = m_mu/m_tau | 0.0588 +- 0.0005 | same | MATCH |
| Table 4: tau, combined | -0.202 + 1.071 i | same | MATCH |
| Table 4: tau, only leptons | -0.192 + 1.083 i | same | MATCH |
| Table 4: tau, only quarks | -0.201 + 1.057 i | same | MATCH |
| Table 3: min chi2_leptons, combined | 11.94 | same | MATCH |
| Table 3: min chi2_leptons, lepton-only | 4.74 | same | MATCH |
| Table 3: min chi2_quarks, combined | 8.40 | same | MATCH |
| Table 3: min chi2_quarks, quark-only | 0.00248 | same | MATCH |
| Table 3: min chi2_comb | 20.3 | same | MATCH |

Beyond the requested fields, the per-observable rows of Table 3 and the non-tau rows of Table 4 were also read off the renders and agree with the file.

## Model B: arXiv:2012.13390 (Yao, Lu, Ding)

| Field (paper location) | Paper value | File | Verdict |
|---|---|---|---|
| Eq. (56) (PDF p.16-17): m_u/m_c | (1.9286 +- 0.6017) x 10^-3 | same | MATCH |
| Eq. (56): m_c/m_t | (2.8213 +- 0.1195) x 10^-3 | same | MATCH |
| Eq. (56): m_d/m_s | (5.0523 +- 0.6191) x 10^-2 | same | MATCH |
| Eq. (56): m_s/m_b | (1.8241 +- 0.1005) x 10^-2 | same | MATCH |
| Eq. (56): theta12^q | 0.22736 +- 0.00073 | same | MATCH |
| Eq. (56): theta13^q | 0.00349 +- 0.00013 | same | MATCH |
| Eq. (56): theta23^q | 0.04015 +- 0.00064 | same | MATCH |
| Eq. (56): delta_CP^q / pi | 0.3845 +- 0.0173 | same | MATCH |
| Eq. (56) text: tan beta, M_SUSY | tan beta = 10, M_SUSY = 10 TeV | same | MATCH (2 items) |
| Eq. (49) (PDF p.11): m_e/m_mu | 0.004737 +- 0.000040 | same | MATCH |
| Eq. (49): m_mu/m_tau | 0.05857 +- 0.00047 | same | MATCH |
| Eq. (49) text: m_tau at GUT scale | 1.30234 GeV | same | MATCH |
| Eq. (68) (PDF p.19): unified best-fit tau | -0.17492 + 1.13648 i | same | MATCH |
| Unified-model chi2 | not in paper (no chi2 in Sec. 6.1 or Eq. 68-69 text) | "NOT FOUND" | Confirmed absent |

## Mismatches

None.

## Not checked (outside the requested fields)

Reference identities (Antusch-Maurer, arXiv:1306.6879, cited as [95] in Model A and [62]/[86] in Models B/C) and the Model C (2006.10722) data were not part of this check.
