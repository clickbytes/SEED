# Review 149 (2026-12-07): what the seed search left out, and what it may have classified wrongly

At the owner's request: "analyse what we left out, what perhaps should not have been classified [as it was]; branch the thinking; research on the basis of what we have and what is available in the world". The object of the review is [`seed-framework.md`](seed-framework.md) (classes M1 to M6, the targets, the scoreboard) and the three pages behind it ([`predictions.md`](predictions.md), [`candidates-by-scale.md`](candidates-by-scale.md), [`uncertainty-sources.md`](uncertainty-sources.md)).

**Read level.** Everything from outside was read on 2026-12-07 through web search summaries and abstract pages (arXiv listings, journal records, collaboration news). No full text was read. Each item is marked as a pointer to read before it is used in a test (the literature-first rule).

## The branching

```mermaid
graph TD
  R[What the seed search left out] --> G[1 gravity in the running]
  R --> D[2 dynamics in cosmological time]
  R --> S[3 selection that gives numbers]
  R --> F[4 flavour symmetry as a mechanism]
  R --> Q[5 consistency with quantum gravity]
  R --> V[6 constants that may not be constant]
  R --> N[7 new routes to the deciding measurements]
  G --> G1[Higgs mass 126 GeV predicted in 2009 by asymptotic safety]
  G --> G2[top mass and top-bottom difference from fixed points]
  D --> D1[relaxion: v set by cosmological evolution]
  D --> D2[self-organised localisation: near-criticality as an attractor]
  S --> S1[Weinberg 1987: a bound on the cosmological constant before its discovery]
  F --> F1[Sumino: why Koide holds for pole masses]
  F --> F2[modular symmetry: one complex parameter tau fixes lepton masses and mixing]
  Q --> Q1[swampland: neutrino masses tied to the cosmological constant]
  V --> V1[DESI 2025: a preference for evolving dark energy]
  V --> V2[cosmological bound on neutrino masses near the oscillation minimum]
  N --> N1[toponium seen at the LHC in 2025]
  N --> N2[JUNO first data, November 2025]
```

## 1. Gravity in the running (class M2 was tested without gravity)

- **Shaposhnikov and Wetterich 2009** (arXiv 0912.0208, Phys. Lett. B 683, 2010): if gravity is asymptotically safe, the Higgs mass is about 126 GeV with an uncertainty of a few GeV, for a wide class of extensions of the Standard Model. Published two and a half years before the discovery (125 GeV). A later analysis with three-loop running gives 129 ± 6 GeV (Kalmykov and Kniehl, abstract seen in the search). The mechanism makes the Higgs quartic small at the Planck scale: it is the condition of leads 41 and 43, with a reason.
- **Eichhorn and Held 2017, 2018** (arXiv 1707.01107, Phys. Lett. B 777; arXiv 1803.04027, Phys. Rev. Lett. 121): fixed points induced by gravity could fix the top Yukawa coupling (top pole mass about 171 GeV in the published version) and, through the hypercharge, the top-bottom mass difference. The authors state that the fixed-point values of the gravitational couplings have not converged quantitatively.

**What we classified wrongly.** M2 ("dynamics: not supported in the Standard Model") was tested only with Standard-Model running (iterations 143 and 145; reduction of couplings by citation). With gravity above the Planck scale there is a published dynamical mechanism that fixes values, and one of its predictions came true before the measurement. Lead 43 is not "a boundary condition without a mechanism" (M3): it is the low-energy reading of an M2 mechanism that includes gravity. The scoreboard sentence "no candidate meets all three conditions" holds for the leads of this repository, not for the world: the 2009 Higgs-mass prediction meets condition 2 (sealed, came true), is weak on condition 1 (one number to a few percent: a few bits) and is under the same 2-sigma strain as lead 43 on condition 3 (the top mass).

## 2. Dynamics in cosmological time (a class that was missing)

- **Relaxion** (Graham, Kaplan and Rajendran 2015, arXiv 1504.07551, Phys. Rev. Lett. 115): the Higgs mass is set by the evolution of an axion-like field in the early universe, far below the cutoff, without new physics at the weak scale and without anthropic selection. This addresses v/M_Pl, the core input for which the framework said "no relation in this repository predicts v".
- **Self-organised localisation** (Giudice, McCullough and You 2021, arXiv 2105.08617, JHEP 10 (2021) 093): with inflation, the critical point of a quantum phase transition becomes an attractor; proposed for the near-criticality of the Higgs quartic, the Higgs mass and the cosmological constant. Its prediction is probabilistic.
- The axion for θ_QCD (named in iteration 116) belongs to the same class: a parameter driven to a special value by a field.

**What we left out.** A class M7, "relaxation in cosmological time", between dynamics (M2) and selection (M5). It is the only published class aimed at v/M_Pl and θ_QCD, and it gives lead 43 a second candidate mechanism besides gravity.

## 3. Selection that gives numbers (class M5 was called "ranges, not values")

- **Weinberg 1987** (Phys. Rev. Lett. 59, 2607): requiring that galaxies form gives an upper bound on the cosmological constant of about 100 times the matter density, and, as a later review reads it, the value was likely to be near the bound. A nonzero value was found in 1998. Reviews call it a prediction; some philosophical treatments are more cautious (it is read as a prediction in hindsight).

**What we classified wrongly.** Selection gives a probability distribution, and a distribution can be tested: the observed value should be typical within the window, not at an edge. That is a test of the sealed kind. M5 should read "predicts distributions; tested by typicality", not "explains ranges, not values".

## 4. Flavour symmetry as a mechanism (Koide was put in M6, "no mechanism known")

- **Sumino 2008, 2009** (arXiv 0812.2090, 0812.2103, review 0903.3640, JHEP): a U(3) x SU(2) family gauge symmetry whose one-loop correction cancels the QED correction, so that Koide's relation holds for pole masses and not for running masses. That is exactly what this repository found and filed as a matter of convention (lead 31; `uncertainty-sources.md` kind 5). The author called the cancellation hard to motivate in 2008; later papers revise the model (arXiv 1701.01921, 1809.00425).
- **Modular flavour symmetry** (Feruglio 2017, arXiv 1706.08749; Criado and Feruglio 2018, arXiv 1807.01125): in the most economical models the neutrino mass ratios, the lepton mixing angles and the Dirac and Majorana phases follow from **one complex parameter, the modulus τ**. Some models give the mass ordering (Weinberg operator: inverted; seesaw: normal) and correlations between θ23, δ, the sum of the masses and the double-beta mass.

**What we classified wrongly or left out.** (a) Lead 31 has a proposed mechanism; it is not pure numerology. (b) The owner's spectral seed (lead 42: one parameter s, many numbers) has a working published relative: τ in modular flavour models, which is literally one parameter from which several numbers follow. Lead 42 should be planned against it, and its cost in bits compared with it. (c) Row E4 of the envelope ("no lead says anything about neutrinos") is true of this repository, not of the world: modular models make neutrino predictions that JUNO, DUNE and Hyper-K will test.

## 5. Consistency with quantum gravity (class M1 stopped at anomalies)

- **Swampland constraints on neutrino masses** (Gonzalo, Ibáñez and Valenzuela 2021, arXiv 2109.10961, JHEP 02 (2022) 088; earlier Ibáñez, Martín-Lozano and Valenzuela 2017, arXiv 1706.05392): putting the Standard Model on a circle can give stable non-supersymmetric anti-de Sitter vacua, which the conjecture forbids; that ties the nature (Dirac or Majorana) and the mass of the lightest neutrino to the cosmological constant.

**What we left out.** M1 (consistency fixes structure, never values) was checked with gauge anomalies only. Consistency with quantum gravity is claimed to bound values. And a trend that `candidates-by-scale.md` placed side by side without comment: **the neutrino mass scale (about 0.05 eV) and the dark-energy scale (2.3 meV) lie within two decades of each other**, the only two fields below the eV. The swampland papers are one proposed link; others exist in the literature (not read here).

## 6. Constants that may not be constant

- **DESI DR2 (March 2025)** (arXiv 2503.14738): evolving dark energy (w0 > −1, wa < 0) preferred at 3.1 sigma from DESI with the CMB, 2.8 to 4.2 sigma with supernovae, depending on the sample. A critical review (arXiv 2512.10585) concludes that ΛCDM is not yet challenged.
- **Neutrino masses from cosmology** (arXiv 2503.14744): with a cosmological constant, the sum of the masses is below 0.053 to 0.064 eV at 95%, at or below the minimum allowed by oscillations (about 0.06 eV); with evolving dark energy the bound relaxes to 0.16 eV. Another joint analysis finds 0.098 eV, a 2.7-sigma measurement (arXiv 2507.16589).

**What we classified wrongly, perhaps.** The cosmological term was treated as a constant input (rank 1 of iteration 118, 123 decades). If dark energy evolves, it is a field, not a number, and the "smallest number" of the ledger changes its nature. The neutrino masses and dark energy are now measured together: the two fields of section 5 are coupled in the data as well.

## 7. New routes to the deciding measurements

- **Toponium** (CMS, arXiv 2503.22382; ATLAS, conference note 2025, 7.7 sigma; CMS single-lepton channel, arXiv 2608.19546): an excess at the top-pair threshold at the LHC, consistent with a quasi-bound state. None of the papers extracts a top mass; a phenomenology paper argues the threshold region is very sensitive to it (arXiv 2511.02040). Row E1 named only an electron-positron threshold scan; the LHC threshold may come first.
- **JUNO** (arXiv 2511.14593, Nature 2026): after 59 days, sin²θ12 = 0.3092 ± 0.0087 and Δm²21 = (7.50 ± 0.12) × 10⁻⁵ eV²; no ordering yet. The clock for row E4 is running.

## What changes in the repository (this review)

| item | change |
|---|---|
| `seed-framework.md` section 3 | M2 split into "without gravity" (not supported) and "with gravity" (published predictions, one came true); new class M7 "relaxation in cosmological time"; M5 "predicts distributions, tested by typicality"; Koide moved out of M6 |
| `seed-framework.md` section 6 | a row for the outside candidates (asymptotic safety, modular flavour) beside the leads |
| `leads.md` | lead 43: two candidate mechanisms (gravity, self-organised localisation); lead 31: Sumino's mechanism; lead 42: modular τ as the published relative; new lead 45, the neutrino and dark-energy scales |
| `predictions.md` | a dated note: the LHC threshold as a route for E1; JUNO first data for E4 (rows unchanged) |

## Steps this opens (none run here; each needs a plan with gates)

1. **Done in iteration 150** ([report](iterations/iter-150-report.md)): came true as written (0.59 σ); today T 1.7 to 2.1. **Read Shaposhnikov and Wetterich at the source** and run their condition with the instrument of iteration 146 at today's inputs: what Higgs mass does it give at the measured top mass, and with what error? This is lead 43 read in the Higgs-mass coordinate, scored as a sealed prediction made in 2009.
2. **Closed by citation (2026-12-07, search summaries):** Martel, Shapiro and Weinberg (astro-ph/9701099) find the observed value "a reasonably likely value to observe" with observers weighted by the fraction of matter in galaxies; Garriga and Vilenkin (astro-ph/9908115) note that this distribution peaks at somewhat larger values than observed; Peacock (arXiv 0705.0898) finds the observed value consistent with the anthropic ensemble without fixing the CMB temperature; the causal entropic principle (Bousso, Harnik, Kribs and Perez, hep-th/0702115, Phys. Rev. D 76, 043513) finds excellent agreement. The verdict depends on the measure (how observers are counted), which is the open problem of the class; a computation here would reproduce one of these measures and add nothing. If dark energy evolves (DESI 2025), these analyses address a different quantity. **Typicality of the cosmological constant** under Weinberg's distribution: where in the window does the observed value sit? Literature first (the published typicality analyses).
3. **Lead 42 against modular τ**: before planning the owner's operator family, compare its bit cost with a published one-parameter family that already works for the leptons.
4. **Done in iteration 151** ([report](iterations/iter-151-report.md)): rows E6, E7. **Copy one modular-flavour prediction into the envelope** as an outside row (ordering, δ, Σm), read at the source, so that JUNO and DUNE test at least one seed-type rule through this repository.

## Limits

Search summaries only; one reader; the selection of branches is this reviewer's; several of the outside programmes (asymptotic safety, swampland, modular flavour) are contested in the literature and are listed as candidates, not as established results.
