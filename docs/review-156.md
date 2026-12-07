# Review 156 (2026-12-07): everything the project knows after iteration 155, and the plan that follows

The owner asked for "a full review, gathering all the knowledge, from which a plan graph, a tree, should grow". This page is that review. The tree is [`plan-graph.md`](plan-graph.md); the process is [`framework-core.md`](framework-core.md). Numbers come from the records named in each row; nothing here is new evidence.

## 1. The question and the answer today

**Question.** Is there a short rule (a seed) from which the free numbers of physics follow? The owner's working guess was that the Higgs quartic λ is that seed.

**Answer after 155 iterations.**
- No seed has been found.
- λ does not generate the other numbers; they set λ.
- One condition on λ lives, at about 2σ: λ = 0 at the Planck scale. It predicts the top pole mass as 170.97 ± 0.48 GeV.
- Every rule that ever predicted one of these numbers before it was measured had a mechanism behind it. None of them was a formula fitted to values. Two of those rules are now strained at about 2σ.
- The best combined candidate does not pay for its choices in bits (iteration 155). From here on, only measurements of the predictions sealed in the envelope can change the answer.

## 2. What is established (the three questions of the project)

| question | result | records |
|---|---|---|
| formulas: do laws share a hidden generator? | they share pieces, and every piece is known physics. F005 (shared pieces, 9.3% of 100 Feynman formulas), F006 (exact limits; not replicated on QUDT), F007 (symmetry and scaling; weak), F008 (π as sphere, cycle or Gaussian). F001 was withdrawn; F003 and F004 are negative | `findings/`, `report.md` §2 |
| numbers: how many are free, and do they follow from few? | 32 inputs (28 in particle physics and gravity, plus the cosmological ones). Numerology is closed by the stopping rule (263 bits in the inputs; each extra leaf needs 43 times more precision). The everyday world depends on a core of five (α, y_e, sin²θ_W, α_s, v/M_Pl) and makes three shapes of dependence: the proton mass through α_s, the electromagnetic pair α and m_e, and the light-quark mass difference | iterations 118, 123, 148, 152; lead 44 |
| framework: what fixes the structure? | symmetry and anomaly cancellation fix the structure and the charges, never the values. The observed generation is the smallest set with a Higgs mass for every fermion. 13 renormalisable operators for one generation | iterations 114, 115, 124, 132; leads 33, 37 |

## 3. The λ programme, complete

| question | result | record |
|---|---|---|
| does λ drive the other couplings? | no: the running shows the others set λ (H-Λ0) | iteration 140 |
| is the Higgs near criticality? | yes: about 1 random point in 1,000 is as close (lead 41) | iteration 134 |
| λ = β_λ = 0 at the Planck scale (strong form) | excluded at 4.4σ | iteration 140 |
| several Planck conditions together | p = 0.040 and 0.033; gate 0.01 not met | iteration 141 |
| bare Higgs mass zero (Hamada, Kawai and Oda) | disfavoured, T = 4.45 | iteration 144 |
| **λ = 0 at the Planck scale (weak form)** | **alive**: T = 2.12, 2.01, 1.68 against three top-mass definitions; prediction 170.97 ± 0.48 GeV (row E1) | iterations 140, 146; lead 43 |
| the 2009 prediction of the Higgs mass from asymptotic safety | came true (0.59σ); with today's top mass the same condition asks for 128.5 ± 1.6 GeV | iteration 150; row E5 |
| the Higgs as the inflaton (critical Higgs inflation uses the same condition) | the tilt came true; strained at about 2σ by Planck + ACT 2025 | iteration 154; rows E9, E10; lead 47 |

## 4. The seed programme, family by family

| family | status | record |
|---|---|---|
| SEED-01, 02 powers and exponentials of one seed | not supported (p = 0.434) | iteration 142 |
| SEED-03 one common scale | not supported in the Standard Model; closed by citation (1991) | iterations 143, 145; review 154 |
| SEED-04 invariants of the running | closed for the Standard Model by citation | Λ5 |
| SEED-05 a common critical point | the one standing result (λ = 0 at M_Pl) | §3 |
| SEED-06 eigenvalues of one operator | **held by the owner** (lead 42). Its benchmark is the modulus τ | lead 42 |
| SEED-07 geometry | the modulus τ of modular flavour symmetry is the published geometric seed (rows E6 to E8). The Z6 quotient narrowed | iteration 136; review 154 |
| SEED-08 a discrete rule | not forced | iteration 115 |
| SEED-09 one scalar field | the Higgs does not drive the couplings; it may drive inflation (E10) | iteration 140; review 154 |
| SEED-10 combinations | candidate form SEED-05 + 09 + 07: **does not pay for its choices** (best −8.15 bits). The form is the owner's decision | iteration 155 |

Outside this repository, by class (`seed-framework.md` §3): asymptotic safety (M2g) made the one numerical hit (E5). Inflation made the tilt hit (E9, E10). Selection made the Λ hit, at loose precision (E11). Relaxation in cosmological time (M7) is the only class aimed at v/M_Pl, and it is not tested here.

## 5. The envelope (sealed predictions)

| row | what | status |
|---|---|---|
| E1, E2 | top pole mass 170.97 ± 0.48 GeV; α_s read from the same condition | open: a top-threshold scan decides; toponium seen at the LHC in 2025 |
| E3 | m_τ = 1776.969 MeV (Koide) | open; post hoc relation |
| E4 | no living lead of ours says anything about neutrinos | — |
| E5 | Higgs mass 126.5 ± 2.2 GeV (2009) | **came true**; strained today through E1 |
| E6, E7 | one modulus τ for the leptons: inverted / normal ordering, δ, Σm 0.0995 / 0.0759 eV | θ12 consistent; Σm excluded if dark energy is constant |
| E8 | τ with leptogenesis: normal ordering, δ in [5°, 40°] or [320°, 355°], Σm 66 to 84 meV | the same dark-energy condition; δ open |
| E9, E10 | n_s 0.960 to 0.967 (R² inflation), 0.97 (Higgs inflation); r 0.003 to 0.005 | **came true**; strained about 2σ by ACT 2025; r open |
| E11 | Λ small and positive, up to about 3 times the matter density (1997) | **came true** at loose precision |

What the envelope can still do: if top mass, r and δ land on their centres, the sealed rows earn +9.6 bits net (iteration 155). That is close to the bar of 10, and it is the only route left to a finding.

## 6. The live leads

| lead | content | state |
|---|---|---|
| 31 | Koide lepton triple; proposed mechanism (Sumino) | E3 |
| 41, 43 | near-criticality; λ = 0 at M_Pl | E1 |
| 42 | the owner's spectral seed | held |
| 44 | the core five, three shapes | no rule predicts α, y_e or v/M_Pl |
| 45 | the neutrino scale and dark energy | coupled in the data (DESI) |
| 46 | the antimatter numbers as one target | E8 |
| 47 | inflation makes A_s and n_s outputs | E9, E10 |
| 48 | nature near symmetric points | described; census with a null not yet run |

Leads 1 to 40 are closed, known physics, or narrowed (`leads.md`).

## 7. Uncertainty and disagreements

Ten kinds of uncertainty are tracked (`uncertainty-sources.md`). The tenth is disagreement between measurements: the neutron lifetime (4 to 5σ), first-row CKM unitarity (2 to 3σ), H0 (above 5σ by some counts), n_s (Planck against ACT), ⁷Li. None of them touches E1. The muon g-2 anomaly was resolved in 2025.

## 8. Held for the owner

1. **Lead 42**: run the spectral seed against the modulus τ, scored by the bit rule (now defined in iteration 155).
2. **SEED-10**: accept, change or reject the form. It does not pay on known numbers; it lives only through E1, E8 and E10.
3. **Iteration 139**: the rerun of the F005 nulls with 5,000 draws. Planned and started once; the output is empty.
4. **Name** (ATLAS collides with CERN's experiment) and **visibility** of the repository.
5. **QUDT**: report four wrong definitions to its maintainers (an outside action).

## 9. Every step still open, in one list

| id | step | who | cost | why |
|---|---|---|---|---|
| S1 | **joint prediction of the top mass and r** from critical Higgs inflation (literature first) | session | 1 iteration | one rule fixing two future numbers earns more bits than two separate rules; the only step that can raise the envelope above the bar |
| S2 | **census of symmetric points** (lead 48): "special" defined first, with a null, over all 32 inputs | session | 1 iteration | confirms or kills the direction of review 154 §5 |
| S3 | **NuFIT 6.0, table 1**: δ and the octant for E6 to E8 | session | small | closes an open column of the envelope |
| S4 | lead 42 against τ in bits | owner, then session | 1 to 2 iterations | §8.1 |
| S5 | the form of SEED-10 | owner | — | §8.2 |
| S6 | iteration 139 rerun | owner, then session | 1 run | §8.3 |
| S7 | relaxation (M7) for v/M_Pl, literature only | session | small | the one class aimed at the core five's hardest number |
| W1 | top mass at a threshold scan (E1, E2, E5) | world | years | — |
| W2 | r from LiteBIRD and CMB-S4-class experiments (E9, E10) | world | years | — |
| W3 | dark energy from DESI and Euclid (E6 to E8, lead 45) | world | 1 to 3 years | — |
| W4 | ordering from JUNO; δ from DUNE and Hyper-K | world | years | — |

## 10. What the method learned (now in `framework-core.md`)

1. Literature first saves whole branches: SEED-03, SEED-04 and Λ typicality were closed by citation.
2. A candidate is finished on known numbers once its bit budget is computed. Rescoring the same numbers again is numerology by another name.
3. Read levels must be written next to every outside number.
4. Every branch must start from a fresh `master`.
5. The working session merges and stops by itself; only the decisions of §8 wait for the owner.
