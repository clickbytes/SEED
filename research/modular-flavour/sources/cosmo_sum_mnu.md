# Upper bounds on the sum of neutrino masses: verbatim provenance

Method: each PDF was fetched with `curl -sL https://arxiv.org/pdf/<id>` into `/tmp/claude-1000/s/863136150263/scratchpad/cosmo/<id>/x.pdf` and text-extracted with `pdftotext` (layout mode and per-page mode). Every quoted string was located with a per-page search, and the PDF page index is given. Nothing was taken from memory.

Text-layer notes:
- The sum symbol Σ is extracted as a stray capital "P" glyph. It has been removed from the quotes below, and the quantity is written as mν, as in the papers.
- Quotes marked [reassembled] come from two-column layouts. Word order follows the extracted text, and line breaks were joined.
- Page numbers are PDF page indices, not printed page numbers.

Papers consulted:
- Planck 2018 results VI, arXiv:1807.06209 (73 PDF pages)
- DESI DR2 Results II, arXiv:2503.14738v3, 9 Oct 2025 (41 PDF pages)
- DESI 2024 DR1 BAO cosmology, arXiv:2404.03002 (71 PDF pages)
- KATRIN, "Direct neutrino-mass measurement based on 259 days of KATRIN data", arXiv:2406.13516v1 (61 PDF pages)

---

## (1) Planck 2018 results VI, arXiv:1807.06209 (Plik likelihood)

**Table 4, PDF p. 40. Row "Σmν [eV]", 95% limits, base ΛCDM + Σmν.**
Column headers as printed: TT+lowE | TT, TE, EE+lowE | TT, TE, EE+lowE+lensing | TT, TE, EE+lowE+lensing+BAO.
Verbatim row (layout text): `Σmν [eV] . . . . . . . . . . < 0.537 < 0.257 < 0.241 < 0.120`
Caption, verbatim: "Note that we quote 95 % limits here."

Values (95% CL, eV):
- TT,TE,EE+lowE+lensing+BAO: **< 0.120 eV**
- TT,TE,EE+lowE: **< 0.257 eV**
- TT,TE,EE+lowE+lensing: < 0.241 eV
- TT+lowE: < 0.537 eV

**Eq. (63b), Sect. 7.5 (neutrino masses), PDF p. 48, verbatim:** "mν < 0.12 eV (95 %, Planck TT,TE,EE+lowE +lensing+BAO)."

**Abstract, PDF p. 1, verbatim:** "Combining with baryon acoustic oscillation (BAO) measurements (and considering single-parameter extensions) ... find that the neutrino mass is tightly constrained to mν < 0.12 eV."

Not extracted: the CamSpec-likelihood equivalent (Table A.2, referenced in the Table 4 caption).

---

## (2) DESI

### 2a. DESI DR2 Results II, arXiv:2503.14738

**Abstract, PDF p. 3, verbatim [reassembled]:** "From the combination of DESI and CMB we derive 95% upper limits on the sum of neutrino masses, finding mν < 0.064 eV assuming ΛCDM and mν < 0.16 eV in the w0 wa model."

**Eq. (29), PDF p. 30, ΛCDM, prior mν > 0:** "assuming a ΛCDM background, we find the marginalized posterior limit mν < 0.064 eV (95%, DESI+CMB). (29)"
- Fig. 16 caption, PDF p. 30: "The constraints assume a prior mν > 0 eV."

**Eq. (30), PDF p. 30:** "mν < 0.069 eV (95%, DESI+CMB[Plik]). (30)"

**Eq. (31), PDF p. 31:** "mν < 0.077 eV (95%, DESI+CMB[L-H]). (31)"

**Table VII, PDF p. 30 (values are 95% upper limits in eV; caption: "...the neutrino mass parameter is allowed to vary assuming a mν > 0 prior.")**
- ΛCDM+mν, DESI BAO+CMB [CamSpec]: < 0.0642
- ΛCDM+mν, DESI BAO+CMB [L-H]: < 0.0774
- ΛCDM+mν, DESI BAO+CMB [Plik]: < 0.0691
- wCDM+mν, DESI BAO+CMB: < 0.0851
- w0waCDM+mν, DESI BAO+CMB: **< 0.163** (w0 = −0.42 +0.24/−0.21, wa = −1.75 ± 0.63)
- w0waCDM+mν, DESI BAO+CMB+Pantheon+: < 0.117
- w0waCDM+mν, DESI BAO+CMB+Union3: < 0.139
- w0waCDM+mν, DESI BAO+CMB+DESY5: < 0.129

**Sect. VIII (neutrinos), PDF p. 31, verbatim:** "Irrespective of which CMB likelihood is used, all three upper bounds are very close to the lower bound mν > 0.059 eV set by neutrino oscillation experiments [167]."

**Sect. VIII, PDF p. 31, NuFit-6.0 mass-ordering analysis, eq. (32) [reassembled]:** "We then determine the upper bounds on this model from a combined analysis of DESI, CMB (with the baseline CamSpec likelihood) and 3-flavor oscillation constraints from NuFit-6.0 [167], assigning equal prior probabilities to either mass ordering. The result obtained is mν < 0.112 eV (95%, DESI+CMB+NuFit-6.0). (32)"

**Conclusions, PDF p. 33, verbatim [reassembled]:** "Assuming a ΛCDM background, the combination of DESI and CMB data give the tightest upper bound on the neutrino mass sum to date, mν < 0.064 eV (95% limit) in our baseline analysis. Although this relaxes to mν < 0.078 eV when using an alternative Planck likelihood [110], both results are approaching the lower bound set by terrestrial neutrino oscillation experiments, mν ≥ 0.059 eV."
- Internal inconsistency: eq. (31) and Table VII give 0.077 and 0.0774 for the L-H likelihood. The conclusions say 0.078.

**Conclusions, PDF p. 33, w0wa, verbatim [reassembled]:** "In the w0 wa CDM background model, when the neutrino mass scale is allowed to vary with physical non-negative prior bounds, the upper limit on mν is significantly relaxed to mν < 0.16 eV (95%, from DESI+CMB) or mν < 0.13 eV (95%, from DESI+CMB+DESY5, the middle result from the three possible SNe samples)"

**Baseline fixed-mass statements (for context, not limits):**
- PDF p. 19, verbatim: "when it is not varied, it is fixed to a default value of 0.06 eV assuming a single non-zero mass eigenstate."
- PDF p. 29, verbatim [reassembled]: "So far, our baseline analysis has assumed the sum of neutrino masses to be fixed to the minimum value allowed by terrestrial experiments under a normal mass ordering, mν = 0.06 eV, modeled as a single massive and two massless states."

**Does DR2 state a limit with a mν ≥ 0.059 eV prior?** No. The 0.059 eV floor appears only as a quoted oscillation bound (PDF pp. 31, 33). The eq. (32) result of 0.112 eV uses a NuFit-6.0 physical model with both orderings given equal prior weight, not a 0.059 eV floor. The model for eq. (32) is not stated in the extracted sentence. Its context compares it with the ΛCDM baseline, eq. (29).

### 2b. DESI 2024 DR1, arXiv:2404.03002

**Abstract, PDF p. 3, verbatim [reassembled]:** "For the flat ΛCDM model with the sum of neutrino mass mν free, combining the DESI BAO and CMB data yields an upper limit mν < 0.072 (0.113) eV at 95% confidence for a mν > 0 (mν > 0.059) eV prior."

**Sect. 7.1, eq. (7.2), PDF p. 43 (printed p. 40), flat ΛCDM, prior mν > 0:** "mν < 0.072 eV (95 %, DESI BAO+CMB). (7.2)"

**Sect. 7.1, eq. (7.3), PDF p. 43, flat ΛCDM, normal-hierarchy prior mν > 0.059 eV:** "mν < 0.113 eV (95 %, DESI BAO+CMB; mν > 0.059 eV), (7.3)"

**Sect. 7.1, eq. (7.4), PDF p. 43, inverted-hierarchy prior mν > 0.10 eV:** "mν < 0.145 eV (95 %, DESI BAO+CMB; mν > 0.10 eV). (7.4)"

**Table 4, PDF p. 41 (printed p. 38), row "ΛCDM+mν, DESI+CMB":** Σmν [eV] < 0.072, with Ωm = 0.3037 ± 0.0053, H0 = 68.27 ± 0.42.
- wCDM+mν, DESI+CMB: < 0.123
- w0waCDM+mν, DESI+CMB: **< 0.195**
- Caption, verbatim: "All constraints on mν assume a model with 3 degenerate mass eigenstates and a minimal prior mν > 0 eV. (See Eq. (7.3) and Eq. (7.4) for the results using other priors.)"
- Caption, verbatim: "Note that the label 'CMB' includes CMB lensing from the combined Planck +ACT likelihood."

**Sect. 7.1 text, PDF p. 44 [reassembled]:** "...for instance, in a w0 wa CDM background, the upper limit from DESI BAO and CMB relaxes to mν < 0.195 eV (for the mν > 0 eV prior)."

**Conclusions, PDF p. 47, verbatim [reassembled]:** "...the combination of DESI BAO and CMB information breaks a geometric degeneracy ... and thus places an extremely tight upper bound on the total mass, mν < 0.072 eV (95% CL)."

**Does DR1 state a limit with a mν ≥ 0.059 eV prior?** Yes, for flat ΛCDM with CMB: mν < 0.113 eV at 95%, eq. (7.3), PDF p. 43. The w0waCDM value (0.195 eV) is quoted only with the mν > 0 prior.

---

## (3) Direct kinematic limit: KATRIN, arXiv:2406.13516

This is the effective electron-antineutrino mass m(νe), from the tritium β-spectrum. It is not Σmν.

**Abstract, PDF p. 3, verbatim [reassembled]:** "Based on the first five neutrino-mass measurement campaigns, we derive a best-fit value of m²ν = −0.14 +0.13/−0.15 eV², resulting in an upper limit of mν < 0.45 eV at 90 % confidence level."

**Conclusions, PDF p. 49, verbatim [reassembled]:** "The corresponding neutrino-mass upper limit is mν < 0.45 eV at the 90 % confidence level. This measurement represents the most stringent upper limit on the neutrino mass from a direct laboratory measurement. For completeness, the Feldman-Cousins construction results in an upper limit of mν < 0.31 eV at the 90 % confidence level..."

Value: **m(νe) < 0.45 eV, 90% CL**, Lokhov-Tkachov construction. Feldman-Cousins gives 0.31 eV, stated for completeness.

---

## (4) Minimal Σmν allowed by oscillations (normal ordering): quotes only, nothing derived

- **Planck 2018, arXiv:1807.06209, Sect. 7.5.1, PDF p. 47, verbatim [reassembled]:** "The Planck base-ΛCDM model assumes a normal mass hierarchy with the minimal mass mν = 0.06 eV allowed by neutrino flavour oscillation experiments."
- **DESI DR1, arXiv:2404.03002, Sect. 7.1, PDF p. 43, verbatim:** "the minimal mass mν = 0.059 eV is not excluded by the cosmological fits."
- **DESI DR1, arXiv:2404.03002, Sect. 7.1, eq. (7.3) context, PDF p. 43, verbatim:** "NH ( mν > 0.059 eV) and IH ( mν > 0.10 eV)"
- **DESI DR2, arXiv:2503.14738, PDF p. 31, verbatim:** "mν > 0.059 eV set by neutrino oscillation experiments [167]" (ref. [167] = NuFit-6.0)
- **DESI DR2, arXiv:2503.14738, PDF p. 33, verbatim:** "both results are approaching the lower bound set by terrestrial neutrino oscillation experiments, mν ≥ 0.059 eV."

Summary: Planck uses 0.06 eV and DESI uses 0.059 eV. Both are quoted from the papers.

---

## Summary table

| Item | Paper | Model / dataset | Value (95% CL unless noted) | Location |
|---|---|---|---|---|
| 1 | Planck 2018 VI, 1807.06209 | ΛCDM+Σmν, TT,TE,EE+lowE+lensing+BAO | < 0.120 eV | Table 4 p.40; eq.(63b) p.48; abstract p.1 |
| 1 | same | TT,TE,EE+lowE | < 0.257 eV | Table 4 p.40 |
| 1 | same | TT+lowE | < 0.537 eV | Table 4 p.40 |
| 2a | DESI DR2, 2503.14738 | ΛCDM, DESI+CMB (CamSpec), mν>0 prior | < 0.064 eV | abstract p.3; eq.(29) p.30; Table VII p.30 |
| 2a | same | ΛCDM, DESI+CMB (Plik) | < 0.069 eV | eq.(30) p.30 |
| 2a | same | w0wa, DESI+CMB | < 0.16 eV (Table: < 0.163) | abstract p.3; Table VII p.30; p.33 |
| 2a | same | ΛCDM, ≥0.059 eV floor | NOT FOUND IN TEXT as a headline limit | eq.(32) 0.112 eV is NuFit-6.0 (both orderings), not a floor prior |
| 2b | DESI DR1, 2404.03002 | flat ΛCDM, DESI BAO+CMB, mν>0 prior | < 0.072 eV | abstract p.3; eq.(7.2) p.43; Table 4 p.41 |
| 2b | same | flat ΛCDM, DESI BAO+CMB, mν>0.059 eV prior | < 0.113 eV | eq.(7.3) p.43; abstract p.3 |
| 2b | same | w0waCDM, DESI BAO+CMB, mν>0 prior | < 0.195 eV | Table 4 p.41; p.44 |
| 3 | KATRIN, 2406.13516 | m(νe) (kinematic, not Σmν), 90% CL | < 0.45 eV | abstract p.3; conclusions p.49 |
| 4 | Planck 2018 / DESI DR1 / DESI DR2 | minimal Σmν, normal ordering | 0.06 eV / 0.059 eV (quoted, not derived) | see section 4 above |

Known issues:
- DESI DR2 L-H value: eq.(31) and Table VII give 0.077 and 0.0774, but the conclusions give 0.078. This is inconsistent within the paper.
- Planck CamSpec (Table A.2) was not extracted.

extracted via: curl -sL of arxiv.org/pdf/<id> into the session scratchpad, then pdftotext -layout and per-page pdftotext -f/-l, with per-page grep for each quoted string. No web search and no memory.
