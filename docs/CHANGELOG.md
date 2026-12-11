# Changelog

## Unreleased

- Resumed the vectorlike-lepton phase continuation. Zero matching mismatch now has witnesses in both CP halves; independently reconstructed controls confirm the alternate branch ([202](iterations/iter-202-report.md), [204](iterations/iter-204-report.md), [206](iterations/iter-206-report.md)).
- Profiled the Majorana mass in the matched classes and quantified the measurement requirements ([205](iterations/iter-205-report.md), [207](iterations/iter-207-report.md), [208](iterations/iter-208-report.md)).
- Found a third viable operator class in the expanded catalogue and bounded the disallowed negative-cosine quark mirror ([209](iterations/iter-209-report.md), [210](iterations/iter-210-report.md)).
- The new operator class has exact-zero witnesses inside the earlier Majorana gap, which is not an alignment discriminator across the expanded catalogue ([211](iterations/iter-211-report.md)).
- Independently verified the new class in both alignments using SVD, Takagi and the full signed tree determinant ([213](iterations/iter-213-report.md)).
- Restricted the quadratic root signs in 24 classes and excluded the equal-coefficient cases in the trace enclosure. Verified that both alignments attain the same fixed Majorana mass to the registered numerical tolerance ([212](iterations/iter-212-report.md), [214](iterations/iter-214-report.md)).
- Independently verified two exact-zero points, one per alignment, at the same preregistered pair of Majorana mass and lepton CP phase within numerical tolerance ([215](iterations/iter-215-report.md)).
- Refined sixteen previously unvisited catalogue strata and found six more feasible strata, but no additional operator class in that shortlist ([216](iterations/iter-216-report.md)).
- Refined the best initial stratum per alignment for the other 26 classes. None passed in this numerical follow-up ([217](iterations/iter-217-report.md)).
- Checked the remaining positive-mirror roots. The coarse z enclosures do not exclude any further root case ([218](iterations/iter-218-report.md)).
- Verified that both alignments also attain the same registered mass, CP phase and atmospheric-angle triplet within tolerance ([219](iterations/iter-219-report.md)).

## v0.27 (2026-12-11)

- Added the [research map](research-map.md), mirrored agent instructions, a bounded expression catalogue and a round audit.
- Preserved the interrupted [iteration 202](iterations/iter-202-report.md) as paused, with its resumption action and no recorded run.
- Recorded the [reciprocal CSD2 reproduction](iterations/iter-203-report.md). The larger root is disjoint from the atmospheric gate in both alignments.
- Consolidated the flavour programme through iteration 201. This includes the [rare-branch phase solver](iterations/iter-184-report.md), the [continuous strong-CP phase bound](iterations/iter-195-report.md), the [shared vectorlike catalogue](iterations/iter-199-report.md), and its [lepton matching sensitivity](iterations/iter-201-report.md).
- The [prediction register](predictions.md) now records E16, E17 and E18 with independent decision rules. Qualifying measurements remain pending.
- Iteration 172, probe 211. The joint information audit quantifies the precision required for E16 plus a CP phase. [Report](iterations/iter-172-report.md).
- Iteration 171, probe 210. E16 registers a quark–lepton atmospheric mixing forecast, with 5.10 gross bits at best for the frozen inputs. [Report](iterations/iter-171-report.md).
- Iteration 170, probe 209: an analytic bound closes the hierarchical branch of the permutation texture without limiting Z. [Report](iterations/iter-170-report.md).
- Iteration 169, probe 208: the published S3 quark texture passes its historical fixture and misses the direct decay ratio with updated masses. [Report](iterations/iter-169-report.md).
- Iteration 168, probe 207: up-sector mass ratios exclude the continuous two-suppression Fourier family over the original range. [Report](iterations/iter-168-report.md).
- Iteration 167, probe 206: exact sector bounds restore synthetic quark retrieval to 32/32; ordered search matches the RL hit count. [Report](iterations/iter-167-report.md).
- Iteration 166, probe 205: a categorical policy-gradient search and an exhaustive control reject the registered two-suppression quark grid. [Report](iterations/iter-166-report.md).
- `docs/foundation.md` (no iteration, nothing run): the two-resident result under tangency (no mass; L11 is the edge of a family), from SPECIAL-THEORY-OF-OBJECTIVITY's computation of 2026-12-09.
- `docs/proposal-world-b-row.md` (no iteration, nothing run; the lab run of 2026-12-09, second round): a proposal, not a sealed row, for a row that singles out world B: the critical top mass of E1/E14 together with Σm_ν beyond E15's kill line (or m_ββ above E15's range); it has no kill line of its own, and its neutrino leg needs evolving dark energy under today's bound. E8 does not conflict with B as a whole: its lightest heavy neutrino (1.5e13 to 6.5e13 GeV) straddles DESSERT P5's thresholds, and only the lower part fits B. Prediction committed first. Linked from `docs/sealed-rows-map.md` and `docs/README.md`.
- `docs/sealed-rows-map.md` (no iteration, nothing run; the lab run of 2026-12-09): every sealed row, E1 to E15, against the lab's question tree: the world it tests (A literally empty, B empty by the meter, C populated), the form of FOUNDATION it assumes (only F1 and F2 at an end point; none assumes tangency or V2), whether it rests on the instability scale (no row's own text does; E12 through DESSERT P10's window, E13 indirectly), and the measurement that decides it. Prediction committed first. One pointer line in `docs/predictions.md` (no row changed) and an entry in `docs/README.md`. `handoff.md` gains a section "State on 2026-12-09" above the old text.
- `docs/foundation.md` (no iteration, nothing run; a request of the lab manager, 2026-12-09): a section on the four forms of FOUNDATION in use (F1 and F2 at an end point, tangency, V2 with a resident) and what depends on the end scale (F2 does, F1 and tangency hardly or not); "no mass" limited to one resident; the SMASH row marked pending the instability scale (AVED C-0011); the E15 pointer in `docs/predictions.md` says that its premise is the nu-MSM's.
- `docs/foundation.md` (no iteration, nothing run): one page for FOUNDATION with the findings of the sibling repository DESSERT (P3 to P10, P12) written in: F1 is met by a boson-type resident, F2 is not and adds no condition, F1 and F2 together predict no mass (for one resident; see the entry below), and the axion of SMASH is an admissible filler that the data do not single out. The README's step 6 and 7 now say this; "2.1σ" is replaced by the record's own T = 2.12.
- README rewritten (no iteration, nothing run; the owner's request): "SEED and FOUNDATION" with the idea in two equations, the chain from SEED to FOUNDATION, the sealed envelope in two camps, what lies beyond the evidence, the related projects of the lab (a block generated from `relations.toml` of `clickbytes/clickbytes`, which also holds the glossary and the consistency ledger). The README of iteration 138 is kept whole in `docs/history/readme-iter-138.md`. The header figure now gives λ(M_Pl) = −0.0103, 170.97 GeV (171.15 with four-loop QCD) and m_t(m_t) = 161.44 GeV instead of the iteration-134 values (−0.0106, 170.8 GeV). `docs/predictions.md` gains a pointer line to E15, which was sealed in DESSERT.
- Project DESERT moved to its own repository, `dessert`, a fork by shared history at `b99c7de` (the owner's request; no iteration, nothing run). Note added to `docs/desert-project.md`; the plan tree's summary now says nine branches.
- Iteration 165, probe 204 (the owner's question; literature, nothing run): the desert between the top mass and the Planck scale as the shared assumption of rows E1, E2, E5, E13, E14. Charter `docs/desert-project.md`: λ(M_Pl) = λ_SM(M_Pl) + D with a budget B = 0.0019; the top mass as the meter (D_obs = +0.009 ± 0.005 today); ledger of residents from 25 papers; work packages P1 to P8; two rules (no rescue, the sum rule). Lead 49; branch G in the plan graph; a new condition on S5 (Higgs inflation's jump).
- Iteration 164, probe 203 (node S11, the owner's question; GPU run, plan first): the condition λ(M_Pl) = 0 of E1 stated for the short-distance MS-bar mass, without the 0.3 GeV measured-to-pole term: m_t(m_t) = 161.44 ± 0.29 GeV, sealed as row E14 (E1 in the same units ± 0.46). Gates passed; the four-loop QCD term moves E1's pole value by +0.18 GeV (+0.20 in print; outcome line under E1). Best case +9.85 bits with 14 rows; 10.79 if α_s is known to ± 0.0001.
- Iteration 163, probe 202 (node S2, closed by citation): no census of Standard Model parameters near special points with a null exists, and none can decide lead 48 (no measure on parameter space; θ_QCD < 10⁻¹⁰ has p 3 × 10⁻¹¹ uniform, 0.49 log-uniform); not run. Its testable form, self-organised localisation (Giudice, McCullough and You 2021), sealed as row E13: H₀ ≈ 3 × 10¹⁰ GeV at today's inputs, r ≈ 10⁻⁸, reheating 1.5 × 10¹⁴ GeV; exclusive with E9, E10, E12 on r. Best case +9.3 bits with 13 rows. No session node left.
- Iteration 162, probe 201 (node S7, closed by citation): relaxation (class M7) takes v as an input (gM²f ~ Λ⁴; one free parameter chosen to give 246 GeV) and works only up to about 10⁹ GeV, so it does not address v/M_Pl. Class M7 annotated, plan graph, tree.
- Iteration 161, probe 200 (node S3): rows E6, E7, E8 against NuFIT 6.0 table 1, both analyses. No row killed. E6's δ = 275° on the inverted-ordering best fit, its ordering disfavoured by Δχ² 6.1 with the Super-Kamiokande atmospheric data; E7 fits that analysis (θ23 −0.85σ, δ +1.8σ); E8's window [5°, 40°] outside the 3σ range with those data, [320°, 355°] outside 1σ. Outcome lines, lead 46, plan graph, tree.
- Iteration 160, probe 199 (node S10, closed by citation): the sealed rows do not form one picture. E8 needs reheating above about 10¹³ GeV: excluded as written with R² inflation (E9), marginal with Higgs inflation (E10), exclusive with SMASH (E12); its heavy neutrinos lower E1's top mass by at least 0.02 to 0.40 GeV (one-loop estimate); under the swampland conjecture every Majorana row is excluded; E1 and E12 compatible. SEED-10 strained; best case +9.4 bits with 12 rows. Consistency note under the rows, leads 45 and 46 annotated, S5 conditioned, tree regenerated.
- Iteration 159, probe 198 (node S9): SMASH (Ballesteros, Redondo, Ringwald and Tamarit 2016) read and sealed as row E12 (axion 50 to 200 μeV, n_s 0.962 to 0.966, r ≳ 0.004, ΔN_eff ≈ 0.03); its n_s is +2.4σ to +3.6σ from Planck + ACT 2025. The Standard Model instability scale computed with `seed.rgegpu` in float64 (first record from the GPU engine): 10^10.65 GeV at M_t 172.57, inside SMASH's window by the model's construction (negative). Watch node W5, lead 47 annotated, tree regenerated.
- Iteration 158, probe 197 (node S8, closed by citation; the owner asked where the dots connect): asymptotic safety gives one robust relation (λ ≈ β_λ ≈ 0 near the Planck scale: rows E5, E1), not a joint rule; the hypercharge coupling and the bottom mass are fitted to its two free gravitational parameters, and the top mass (171 to 182 GeV across truncations) has no stated error. Class M2g annotated; nodes S9 (intermediate scale, SMASH) and S10 (consistency of the sealed rows) added; tree regenerated.
- Iteration 157, probe 196 (the owner's "DNA of the Universe" concept, checked): confirmed parts are known physics; a scale-dependent law of electromagnetism (H3) is excluded where tested (Coulomb exponent within 3e-16, photon mass below 1e-18 eV); the fractals of discharges come from Laplacian growth (viscous fingering has the same dimension); the prototype F(x, t, s) predicts nothing as written; H5 holds where computed; the 8-D vector repaired; no new lead. Plan graph node X6, tree regenerated, handoff and owner checkpoint updated.
- Compute documented in full: `experiments/2026-12-07-compute/` (GPU peak and one-loop toy against 16 CPU threads; `check_engine.py` with its recorded output), `docs/compute.md` tied to those outputs (recorded speeds 645,000, 5.3 million and 10.7 million draws per second; the first run's numbers kept as the spread); README (tests, reproduce, repository map with the live plan pages and the engine), `owner-checkpoint.md` (after iteration 156), `handoff.md` (iteration 156, the engine).
- Iteration 156, probe 195 (node S1, closed by citation): critical Higgs inflation gives no joint prediction of r and the top pole mass (Bezrukov and Shaposhnikov 2014; Hamada, Kawai, Oda and Park 2014, 2015; Hamada 2015; Hamada et al. 2021): r is set by ξ, free near criticality; the top mass only tunes the distance to the critical point. Row E12 not sealed; the envelope stays at most +9.6 bits.
- `docs/compute.md` and `seed.rgegpu` (owner: use every resource of the machine, optimise further): the three-loop Standard Model running of `rge134.py` on the GPU, many draws at once; the CUDA source is generated from `rge134.beta` (nothing transcribed by hand); float64 equals `rge134.run` to 15 digits; speeds 557,000 (float64), 5.7 million (mixed: state in float64, beta in float32, error below 10⁻⁸ in λ) and 11.5 million (float32) draws per second, against 46 for `rge134.run`; rule: reduced precision is a search, records are recomputed in float64; 8 tests (GPU tests skip without the DLL).
- `handoff.md`: where the work stopped after iteration 155, for the next person or session; the held iteration 139 (plan and script) pushed on its own branch `iter-139`, no pull request.
- `docs/plan-tree-full.md`: the whole plan as one tree (57 leaves in 8 branches: formulas, numbers, structure, branch Λ, seed families, outside rules, envelope, process), generated by `scripts/make_plan_tree.py` from one list, which also writes the board view.
- Owner's request to systematise the work and gather all knowledge into a plan tree: `docs/framework-core.md` (how the work runs: layers, one step, weight of results, read levels, numbering, who decides, canonical and history pages), `docs/review-156.md` (full review after iteration 155), `docs/plan-graph.md` (the only live plan, a mermaid tree with node cards). `plan-tree.md` marked as history; pointers in `report.md`, `owner-checkpoint.md` and the docs index.
- Iteration 155, probe 194: the candidate SEED-10 form scored by the framework's bit rule: best case −8.15 bits (−1.76 without the charge for choosing three families): it does not pay for its choices. Known numbers cannot make it a finding; the sealed rows could (+9.6 net if top mass, r and δ land on centre).
- `docs/review-154.md` (owner: "analyse everything more carefully, did we miss something"): inflation was the largest omission (R² and Higgs inflation predicted the tilt n_s before it was measured; now strained at about 2σ); every prediction of these numbers that came true came from a mechanism, none from a fitted formula; SEED-03 closed by citation; SEED-07 and SEED-09 reclassified; a candidate form for SEED-10; disagreements between measurements added as uncertainty kind 10; leads 47, 48. Iteration 154, probe 193: rows E9, E10, E11 in the envelope.
- Iteration 153, probe 192 (owner's question on antimatter): lead 46, the antimatter numbers (CP phases, θ_QCD, baryon density) as one target; row E8, one modulus τ fixing the neutrinos and, through leptogenesis, the matter-antimatter asymmetry (Okada et al. 2021): normal ordering, δ_CP in [5°, 40°] or [320°, 355°], Σm 66 to 84 meV (excluded if dark energy is constant).
- Iteration 152, probe 191 (owner's question: group phenomena by the shape of their plots): 9 shape groups against 9 fields; the one group across fields is the shape of the proton mass (molecules, stars, the vacuum-energy ratio contain m_p); without it the electromagnetic phenomena form one group in α and m_e. No other shared shape.
- Review 149, step 2 closed by citation: the observed cosmological constant is typical or mildly low under the published anthropic and entropic measures (Martel, Shapiro and Weinberg; Garriga and Vilenkin; Peacock; Bousso et al.); the verdict depends on the measure. Framework class M5 updated.
- Iteration 151, probe 190: rows E6 and E7 in `predictions.md`, the two modular-flavour models of Criado and Feruglio (2018), one modulus τ for the lepton sector: θ12 consistent with JUNO; the sums of neutrino masses (0.0995, 0.0759 eV) are excluded by DESI 2025 if dark energy is a constant and allowed if it evolves.
- Iteration 150 (`experiments/2026-12-07-iter150/`), probe 189: the 2009 Higgs-mass prediction of asymptotic safety came true at its stated precision (126.5 ± 2.2 against 125.20, 0.59 σ); at today's top mass the same condition gives 128.5 ± 1.6 GeV (T 1.7 to 2.1), the strain of lead 43; row E5 added to `predictions.md` with its outcome.
- `docs/review-149.md`: what the seed search left out and classified wrongly (gravity in the running and the 2009 Higgs-mass prediction of asymptotic safety; relaxation in cosmological time; selection tested by typicality; Sumino's mechanism for Koide; modular flavour symmetry as the relative of lead 42; swampland links of neutrino masses and dark energy; DESI 2025; toponium; JUNO). `seed-framework.md` reclassified (M2g, M7, M5, Koide out of M6; outside rows in the scoreboard); leads 31, 42, 43 annotated; new lead 45; a dated note in `predictions.md`.
- `docs/seed-framework.md`: the framework for the seed search (what counts as found: net bits after the look-elsewhere charge, a sealed prediction that came true, robustness to the uncertainty checklist; targets by reach; classes of rule by mechanism; three kinds of test; the scoreboard of the leads).
- Iteration 148 (`experiments/2026-12-07-iter148/`), probe 188: `docs/candidates-by-scale.md` and `docs/figures/candidates-by-scale.svg`, every free input by field and energy scale (a shared core of five inputs felt by most fields; 21 of 32 felt by one field; counts peak at the nuclear and flavour scales; all trends already in the literature).
- Iteration 147 (`experiments/2026-12-07-iter147/`), probe 187: `docs/predictions.md`, the sealed envelope of predictions (top pole mass 170.97 ± 0.48 GeV, α_s reading of the same condition, Koide m_τ 1776.969 MeV, no lead on neutrinos); `docs/uncertainty-sources.md`, the nine kinds of uncertainty with the budget of lead 43.
- Iteration 146 (`experiments/2026-12-07-iter146/`), probe 186: the critical top mass with the matching fits of Buttazzo et al. is 170.97 ± 0.48 GeV (watch list); the earlier 170.81 stands within its error; lead 43 alive (T 2.12, 2.01, 1.68).
- Branch Λ (plan `docs/plan-lambda.md`) and iteration 140 (steps Λ1 to Λ3, `experiments/2026-12-07-iter140/`), probe 180 (provisional id), lead 43: the Higgs quartic does not set the other couplings; weak criticality alive at 1.9 to 2.3 sigma; strong form excluded at 4.4 sigma.
- Iteration 141 (branch Λ step Λ4, `experiments/2026-12-07-iter141/`), probe 181 (provisional id): of four Planck-scale conditions from the literature only λ = 0 is met at the measured point; sources of iterations 134 and 140 read at the source.
- `docs/lambda-verdict.md` and `docs/figures/lambda-verdict.svg` (`scripts/make_lambda_verdict_figure.py`): verdict of branch Λ.
- Iteration 142 (seed families SEED-01/02 on nine fermion masses, `experiments/2026-12-07-iter142/`), probe 182 (provisional id); fermion masses of PDG 2024 added to `data/pdg-2024/values.md`: not supported (p = 0.434).
- Iteration 143 (SEED-03, gauge-coupling unification, `experiments/2026-12-07-iter143/`), probe 183 (provisional id): instrument gate missed by 0.0012, no verdict.
- README: new top figure `docs/figures/seed-function.svg` (the seed as an inverse problem, curves computed from the iteration-134 profile) and `docs/seed-function.md`; the former header moves to the constants section.
- `research/electron-proton-seed/`: the owner's independent notes translated into English, scripts re-run (probe 179).

## v0.26 (iterations 127 to 138, 2026-12-07)
- Iteration 138: symmetries of the ODEBench systems against shape-matched nulls (`data/odebench/`, `experiments/2026-12-07-iter138/`), summary item 56, probe 178; review-128 item 7 route 2.
- Iteration 136: the Z6 quotient against the fermion skeleton in three larger spaces (`experiments/2026-12-07-iter136/`), summary item 55, probe 177; lead 40 narrowed, review-128 item 2 done.
- Documentation: infographic of iteration 134 in the README (`docs/figures/lambda-criticality.png`, `experiments/2026-12-07-iter134/figdata134.py`, `figure134.py`); `docs/report.md` brought up to iteration 135; `docs/classification.md` (classification of inputs and symbols, owner's question); lead 42 (the owner's spectral seed, held); owner checkpoint.
- Iteration 135: equations of motion allowed by rotations, Lorentz and Galilean boosts (`experiments/2026-12-07-iter135/`), summary item 54, probe 176; review-128 item 7 route 1.
- Addendum to iteration 133 (post hoc): the operator count checked against the published numbers of Constantin et al. (`experiments/2026-12-07-iter133/opfreq133.py`), probe 175; review-128 item 5 updated.
- Iteration 134: near-criticality of the Higgs tested with three-loop running against two priors (`experiments/2026-12-07-iter134/`), summary item 53, probe 174, lead 41, watch-list row (top pole mass).
- Iteration 133: F005 and F006 on the corpora of Constantin et al. (`data/physics-formulae-patterns/`, `experiments/2026-12-07-iter133/`), summary item 52, probe 173.
- Iteration 132: exact count of operators allowed by symmetry (`experiments/2026-12-07-iter132/`), summary item 51, probe 172; lead 33 made exact.
- Iteration 130: larger nulls for F006 to F008 and one table of 21 gated tests with corrections (`experiments/2026-12-07-iter130/`), summary item 50, probes 170 and 171.
- Iteration 129: published Higgs-vev windows read and set next to iteration 127 (`experiments/2026-12-07-iter129/`), summary item 49, probe 169; upper edge of iteration 127 corrected; Geng and Marshak (1989) read in full.
- Iteration 128: review of the whole project (`docs/review-128.md`, `experiments/2026-12-07-review128/`), summary item 48, lead 40, probes 166 to 168; lead 33 and the count of inputs narrowed.
- Iteration 127: the seed as a one-parameter slice (`experiments/2026-12-07-iter127/`), summary items 46 and 47, lead 39, probes 163 to 165.

## v0.25 (iterations 122 to 126, 2026-12-07)
- Iteration 126: `docs/report.md`, audit of experiment paths named in the report (test added, 109 tests), stopping rule, corrections to summary items 33 and 34.
- Iteration 125: map of the conditions for hydrogen and deuterium (`experiments/2026-12-07-iter125/`), summary item 45, lead 38, probes 161 and 162.
- Iteration 124: enumeration of anomaly-free chiral sets (`experiments/2026-12-07-iter124/`), summary item 44, lead 37, probes 159 and 160; prior-art note.
- Iteration 123: scale sensitivity table (`experiments/2026-12-07-iter123/`), summary item 43, lead 36, probe 156. Erratum to iterations 114 and 115 after an external review (`experiments/2026-12-07-erratum115/`, notes in both reports, README wording narrowed).
- Replication of F005 to F007 on the QUDT quantity-kind definitions: `src/seed/qudt.py` (reader, gloss mapping, dimension conversion), `tests/test_qudt.py` (planted recovery, 7 tests), `experiments/2026-12-07-iter122/`, constants vocabulary in `data/qudt/`, optional dependency `latex` (antlr4 4.11.1) in `pyproject.toml`. Results in `findings/` (F005 transfers, F006 not reproduced, F007 undecided), summary item 42, lead 35, negatives entry, probe 155.

## v0.24 (2026-12-07, analysis note and iteration 121)
- Full analysis of directions (`docs/analysis-120.md`) with three computations (`experiments/2026-12-07-analysis120/`: evidence budget, replication power, structure counts). Iteration 121: feasibility of five candidate second sources; QUDT snapshot in `data/qudt/`. Leads 32-34, summary items 40-41, negatives entry and a rule on replication power, power notes in F006 and F007.

## v0.23 (2026-12-07, iterations 118-120)
- Iteration 118: operator dimension of the 33 free inputs against their smallness. Iteration 119: flavour sector, Koide-type look-elsewhere over nine masses. Iteration 120: second independent source, Wikidata and web, negative. Leads 30-31, summary items 37-39, negatives entry, synthesis section 11 (`experiments/2026-12-07-iter118/`, `iter119/`, `iter120/`).

## v0.22 (2026-12-07, iterations 115-117)
- Iteration 115: anomaly cancellation against the number of colours and generations. Iteration 116: recount of free inputs with cosmology (33), axion bookkeeping, economy table. Iteration 117: H-conic on boost-type formulas. Leads 27-29; summary items 34-36; synthesis section 10 (`experiments/2026-12-07-iter115/`, `iter116/`, `iter117/`).

## v0.21 (2026-12-07, iteration 114)
- Iteration 114: anomaly-forced charges, thresholds set by alpha and masses, dark-matter and cosmic coincidences with the meter (`experiments/2026-12-07-iter114/`); `data/cosmology/values.md`; leads 24-26; negatives entry for rounded inputs.

## v0.20 (2026-12-07, iteration 113)
- Iteration 113: the universal skeleton and where pi travels (120 formulas, six named constants, association with h and epsilon); F008 extended; lead 23 recorded (`experiments/2026-12-07-iter113/`).

## v0.19 (2026-12-07, iteration 112 and the synthesis note)
- Iteration 112: counts of dependency graphs, equivalent seed choices, shape of the ledger graph against random graphs; side answer on mass scales (`experiments/2026-12-07-iter112/`). `docs/synthesis.md`: analytical map with candidate tests (`experiments/2026-12-07-synthesis/`). Leads 16 to 22 added for the owner's questions. No new finding.

## v0.18 (2026-12-07, iterations 108-111)
- Documentation consolidation (108); history ledger of iterations 1-108 with 22 error events (109, `docs/history/`); its analysis (110); `docs/lessons.md` and methodology rule 16 (111). No new physics claim.

## v0.17 (2026-12-07, iteration 107)
- CUDA numerology meter and F003 extended to 6 leaves (iteration 107). `meter.make_nulls` factored out of `calibrate`.

## v0.16 (2026-12-07, iterations 101-106)
- F001 check with the authors' units (101); one more source search (102); constants map, PDG 2024 values, running of alpha, unification test, pi in n dimensions, count of independent inputs (103-106); README rewritten around the findings.

## v0.15 (2026-12-06, iterations 97-100)
- `data/feynman-units/` (the authors' units.csv, third-party copy), iterations 98-99: my dimensions agree in 96%, F007 and F008 hold with the authors' units; summary item 24.

## v0.14 (2026-12-06, iterations 94-96)
- Erratum for iteration 91 (parser bug), external dimension map (`dimmap94.py`), Lagrangian parser (`iter95.py`); F006-F008 marked as not confirmed externally; summary items 22-23.

## v0.13 (2026-12-06, iterations 91-93)
- `data/wikipedia/`, `data/wikipedia-lagrangian/` (CC BY-SA), `extract91.py` (mechanical LaTeX extraction), experiments 91-92, summary item 22.

## v0.12 (2026-12-06, iterations 87-90)
- `docs/limit-tree.md`, experiments 87-88, summary item 21.

## v0.11 (2026-12-06, iterations 78-86)
- F008; `docs/leads.md`; experiments for iterations 78-85; summary item 20.

## v0.10 (2026-12-06, iterations 74-77)
- F007 replication on the own corpus; cross-corpus limit patterns (negative); summary item 19.

## v0.9 (2026-12-06, iterations 70-73)
- Experiments for iterations 70-72 (Noether finder on Lagrangians, rotation generator, total-derivative extension); summary item 18.

## v0.8 (2026-12-06, iterations 64-69)
- F007; `scripts/audit_docs.py` with a test; experiments for iterations 64-68.

## v0.7 (2026-12-06, iterations 43-63)
- `findings/` (F001-F006), `docs/critical-review.md`, `docs/definitions.md`; `seed.feynman` (the 100 Feynman equations and the 20 bonus equations with dimension assignments and a homogeneity checker), `seed.corpus.families` (21 parent-limit-child entries), data under `data/feynman/` and `data/xray/` (K, L lines); experiment scripts for iterations 43-62.

## v0.6 (2026-12-06, iterations 30-42)
- Sourced K/L X-ray line data (xraydb) in `data/xray/`; Moseley free-shift and relativistic-term fits, subsample and extrapolation controls; the thread is closed pending a primary table. Several registered gates failed (31, 32, 33 partly, 35, 36, 40, 41) and are recorded in `negatives.md`.

## v0.3 (2026-12-06, iterations 21-29)
- Iterations 26-28: per-class shuffled-domain p-values, domain-balanced subsamples, the same controls on the non-physics corpus; summary and owner checkpoint refreshed (29).
- Retraction of the Moseley degeneracy claim (21); leave-one-out and Kepler profile (22); actinide row for the ionisation rule (23); shuffled-domain null for analogy classes (24), added to the package and CLI (`analogy --shuffle N`); pointers to the correction (25).

## v0.2 (2026-12-06, iterations 1-20)

**Instrument**
- `seed.fit`: one-variable law search with chance nulls (jitter, monotone-matched), `mode="scale"|"affine"|"mdl"`.
- `seed.meter`: near-integer (`match_integer`) and near-fraction (`match_rational`) matched nulls; erratum for the first near-integer criterion (iteration 11).
- `seed.split`: frozen train/held-out split of the corpus (data/splits/corpus-split-v1.json).
- `seed.atlas.shells`: Madelung + Hund atoms, harmonic-oscillator nuclei, diatomic MO filling.
- `seed.corpus.other_sciences`: 31-equation chemistry/biology/economics null corpus.
- `seed experiments list|run`: one entry point for every experiment script.

**Data**
- `data/ionization/ionization-energies.json` (secondary source), `data/quarks/quark-masses.json` (secondary and old).

**Findings (all in `docs/negatives.md`, `docs/summary.md`, `experiments/probes.md`, 67 rows)**
- Law search: recall curves; tie-aware recall 100% at noise <= 1e-3; MDL ranking lifts recall for short laws (74% to 92%) and hurts long noisy ones.
- Meter: blind above ~1e-5 precision for 3-leaf formulas, 95% recall for 4-leaf formulas at <= 1e-8; no CODATA ratio matches a 4-leaf formula within uncertainty.
- Koide relation: -0.9 sigma, chance 0.2-0.6% within its family; quark triples: not evidence.
- Filling operators: atoms 35/36 multiplicities, diatomics 8/8 with one external input; ionisation-sign rule 74-86% up to Z = 54, none beyond.
- Nuclei: not reproduced without supplying the answer in three model families.
- Pure numbers in FIXED laws: 55% are 1, 21% small rationals, 19% contain pi, mostly from geometry.

**Process**
- 20 pre-registered iteration plans with gates; every failure and every erratum recorded; each iteration merged by pull request with a review comment.
