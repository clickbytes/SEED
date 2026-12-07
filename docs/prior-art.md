# Prior art (stage 2, first pass)

**Method:** eight web searches on 2026-12-06 (standard mode). Only titles,
abstracts and summaries were visible; **no full text was read**. Every row
below is therefore "what the abstract says", not an assessment of the paper.
"Not found" means not found in this shallow pass, **not** that it does not
exist. This pass scopes the work; it does not close it.

Tags: `found` = prior art exists for the idea; `partial` = adjacent or
different method; `not found` = nothing located.

## Per component

| Component of this project | Tag | What the search returned |
|---|---|---|
| Dimensionless groups from data (Buckingham Pi + learning) | **found** | Bakarji, Callaham, Brunton, Kutz, *Dimensionally consistent learning with Buckingham Pi* ([arXiv 2202.04643](https://arxiv.org/pdf/2202.04643), Nature Comput. Sci.); Xie et al., *Data-driven discovery of dimensionless numbers and governing laws* ([Nat. Commun. 2022](https://www.nature.com/articles/s41467-022-35084-w.pdf), [arXiv 2111.03583](https://arxiv.org/pdf/2111.03583)); Yuan and Lozano-Durán, IT-π ([arXiv 2504.03927](https://arxiv.org/pdf/2504.03927)). All work from measurement data and note the non-uniqueness of Pi bases. |
| Share of a *law corpus* fixed by units alone (determinacy, residue) | **not found** | Nothing located that counts, over a corpus of known equations, how many are fixed up to one pure number. The data-driven papers above use Buckingham as a tool, not as a measure of a corpus. Weak search; check before claiming novelty. |
| Equation discovery with dimensional analysis | **found** | Udrescu and Tegmark, *AI Feynman* ([arXiv 1905.11481](https://arxiv.org/pdf/1905.11481), Sci. Adv. 2020): dimensional analysis, symmetry, separability; 100 Feynman-Lectures equations. |
| Numerology significance: probability that a short formula fits by chance | **found, partial** | Amir, Lemeshko, Tokieda, *Surprises in numerical expressions of physical constants* ([arXiv 1603.00299](https://arxiv.org/pdf/1603.00299), Amer. Math. Monthly 2016): counts expressions built from known constants by digit length to estimate the fluke probability, using the Lenz 6π⁵ case. A systematic numerical search with stated significance also exists: *Numerical search for a fundamental theory* ([arXiv hep-th/0701147](https://arxiv.org/pdf/hep-th/0701147)). Look-elsewhere accounting is standard in particle physics ([arXiv 1005.1891](https://arxiv.org/pdf/1005.1891)). **Consequence:** the meter's idea is not new; what may be new is running the identical search on random nulls and printing the evidence budget with it. Unverified. |
| Parameter counts for the Standard Model | **found, counts disagree** | 19 free parameters, or 28 with neutrino masses and mixing (lattice review, [arXiv 1007.1444](https://arxiv.org/pdf/1007.1444)); 18 plus 7 or 9 neutrino parameters ([arXiv 1709.10508](https://arxiv.org/pdf/1709.10508)); 26 = 19 + 7 in a cosmology text ([arXiv astro-ph/0510731](https://arxiv.org/pdf/astro-ph/0510731)); 27 or 29 for Dirac or Majorana ([arXiv 1811.07396](https://arxiv.org/pdf/1811.07396)); parameter counting for neutrino mixing ([arXiv hep-ph/0002299](https://arxiv.org/pdf/hep-ph/0002299)). The disagreement is about the strong CP angle and Dirac versus Majorana. **The ledger's 26 follows the "19 + 7, Dirac" convention.** |
| Number of fundamental *dimensionful* constants | **found, adjacent** | Duff, Okun, Veneziano, *Trialogue on the number of fundamental constants* ([arXiv physics/0110060](https://arxiv.org/abs/physics/0110060), JHEP 2002): Okun counts three, Veneziano at most two, Duff zero. Matches the project's reading that dimensionful constants are units and the physics sits in dimensionless parameters. |
| Dependency graph of parameters with verification precision | **not found** | No located work builds a "composed-from" graph of measured parameters with the precision of each composition. Shallow search; likely to exist in some form (textbook electroweak and atomic relations are exactly this). The ledger organises known material rather than discovering any. |
| Cross-domain analogy among laws | **partial** | Romiti, graph-based framework over 659 laws with link prediction ([arXiv 2508.05724](https://arxiv.org/html/2508.05724v2); self-reported, not peer reviewed): a semantic graph of equations, proposing analogies. Tonti's classification of physical variables and structural analogies appears via a type-system paper ([CEUR 2964](https://ceur-ws.org/Vol-2964/article_203.pdf)). Neither abstracts to functional-form skeletons as `seed.analogy` does; whether that gives different results is untested. |
| Koide relation status | **found** | Belle II tau mass, 1777.09 ± 0.08 ± 0.11 MeV ([arXiv 2305.19116](https://arxiv.org/pdf/2305.19116), via a 2024 review [arXiv 2405.16512](https://arxiv.org/pdf/2405.16512)). Koide's prediction is 1776.97 MeV; the difference is about +0.12 MeV, roughly 0.9 sigma. A discussion of what physics the relation could carry: [arXiv 1809.00425](https://arxiv.org/pdf/1809.00425); other relations: [arXiv physics/0602118](https://arxiv.org/pdf/physics/0602118). |
| Composition operators for matter across scales (ATLAS) | **not searched** | Deferred. Candidates to look for: effective field theory, renormalisation group, multiscale representations, cluster expansions, atomistic ML potentials. |
| Co-variation of constants (D9), running couplings (D5), universality (D7), flavour models (D6) | **not searched** | Deferred; all are literature rather than code. |

## What this changes

1. **Meter: reposition.** It is a re-implementation of an existing idea with
   one addition. Do not describe it as new. Cite Amir et al. next to it.
2. **Determinacy: possibly new, not yet established.** Worth a second, deeper
   search before any claim.
3. **Ledger: organisational, not a discovery.** Its value is that counts,
   edges and precisions are in one checked place, with the 26-vs-28
   convention made explicit.
4. **Analogy: the closest competitor is the graph-learning line.** A fair
   comparison would run both on the same corpus. Not done.
5. **Koide has a confirm-mode datum now:** Belle II's 1777.09 ± 0.14 MeV, a
   measurement that played no part in the 1981 formula, lies 0.9 sigma from
   the prediction. Recorded as probe 003's confirmation; it neither refutes
   nor proves anything beyond the 1-in-a-few-hundred coincidence level
   already computed.

## Not verified here

- The PDG's own Standard Model parameter count (the review text was not
  returned).
- The `verified_to` precisions in `seed.ledger` marked as recollection.
- Whether Belle II 1777.09 ± 0.14 or the CODATA-listed 1776.86 ± 0.12 is the
  better current value; both appear in this repo and they differ by 1.4 sigma.

## Anomaly-free chiral sets (added for iteration 124; corrected after reading two of the papers)

Read in full text (2026-12-07): **Batra, Dobrescu and Spivak, hep-ph/0510181** and about 84% of **Cebola, Emmanuel-Costa, Gonzalez Felipe and Simoes, arXiv 1409.0805** (the last part came back only as a summary). Not read, known from search summaries only: Geng and Marshak (1989), Minahan, Ramond and Warner (1990), arXiv 1812.04602 (Diophantine analysis).

- Batra et al. state, citing Geng and Marshak, that for Standard Model representations the anomaly conditions fix the hypercharges up to scale ("assuming that not all of them are zero") and that the minimal chiral set is a Standard Model generation; they give no derivation of it. Their tables list integer-charge sets for a single U(1) (13 sets for 5 to 9 fermions under a stated criterion on the maximum charge), not counts by size for SU(3) x SU(2) x U(1). Accidental global symmetries are not mentioned; Yukawa gauge invariance enters only as a constraint on a new U(1).
- Cebola et al. search SU(3) dimension up to 10 and SU(2) dimension up to 5 with rational hypercharges, find four families of sets with three chiral multiplets (Table 2) and, in an SU(5)-species search (representations up to dimension 50), 20 sets of at most 6 species (Table 5). They consider Yukawa terms for the new fields and then set that mechanism aside; accidental global symmetries are not discussed in the text read.

Consequence: the existence and minimality of the Standard Model generation is known; a count of sets by size inside a small space, cross-tabulated with a Higgs mass for every fermion, with the number of accidental U(1)s and with the charges of hydrogen and deuterium, was not found in these two papers. That does not show it is absent from the literature (only two papers were read). Iteration 124 is a recomputation, not a claim of novelty.
