# SEED — has the research moved forward? (assessment 2026-12-15, after phase 2 + audit)

Short answer: the ENGINE moved forward a lot; the SCIENCE moved forward a little, and only in the negative direction (closed search space). No SEED candidate exists; classification remains UNRESOLVED.

## 1. What measurably advanced
| Area | Before phase 2 | Now | Evidence |
|---|---|---|---|
| Search unit | single literature models (anecdotes) | declared grammar: census of up to 186 Weinberg-operator A4/S4 models (<=167 distinct) | census_modular.py, census_dedupe.py |
| Validation | internal tests only | end-to-end reproduction of a PUBLISHED benchmark (W2, 1e-4) | V01 |
| Predictivity | fits only with P >= N_obs | gCP real basis built (A4: X=1; S4: numerical X, 3e-15) -> 24 models with P=4 < 5: first genuinely predictive test | gcp_basis.py, D1 stage 3 |
| Closed space | 4 individual models/branches | + 19 tau-only census models (14 distinct): SEARCH_SPACE_EXHAUSTED for that sub-grammar | D1 stage 1 |
| Reward | hand-entered | script-computed from measured fields; bandit reads it | scoring.py, research.py |
| Numerology | untested | owner's 'simple numbers / 1/x' idea tested with look-elsewhere nulls: no excess; Koide = post-hoc (P~3e-3) | N01-N04 |
| Data provenance | some values from memory | lepton masses + Planck bounds verified at source; benchmarks double-extracted (33/33) | FINDINGS audit items |

## 2. What did NOT advance (honest)
- No new physics claim. Everything is a reproduction, a falsification of existing proposals, or a closure of a declared search space.
- Evidence maturity of the core SEED nodes is unchanged (max 3 for closed/falsified nodes; open generative nodes 0-1).
- Branches never seriously run: baryogenesis (blocked), information causality (F01b), UV-safe SM extensions (D3), A5 and quarks in the census.
- Information accounting (bits) still too weak to discriminate between reasonable models; not applied to the census.
- Bandit design flaw: falsification reward is treated as future promise (disclosed; needs owner decision).

## 3. Is this 'forward' for SEED?
Yes, in the sense the master prompt values: a reproducible engine + an exhausted, explicitly bounded hypothesis class is a legitimate result (SEARCH_SPACE_EXHAUSTED), and falsification is rewarded.
No, in the sense of finding a generative pattern: the observed meta-pattern is that minimal modular structures miss s12^2 (~0.49 vs 0.31) unless extra couplings are added, and extra couplings remove predictivity. Whether the gCP (P=4) stage breaks this pattern is the open question D1 stage 3 answers.

## 4. Decision rule for the next phase (frozen now, before stage-3 results are read)
- If stage 3 has >=1 survivor (chi2<=9, Sum m_nu<=0.120 eV) that also beats the look-elsewhere rate: freeze its predictions (delta_CP, Sum m_nu, m_bb), run an information-accounting comparison vs the free-parameter baseline, and make it node C02b (maturity 2).
- If 0 survivors: declare the A4/S4 Weinberg gCP grammar exhausted; next grammar = see-saw + A5 + quark sector, or stop the modular branch and reallocate to D3/F01b.
- If survivors exist but the negative control shows random targets are fitted at a similar rate: classify 'fits, not evidence'.

## 5. Stage-3 outcome (appended 2026-12-15, read with the frozen rule above)
23/24 gCP models fit NuFIT 6.0 (18 also Sum<=0.12 eV) BUT 10/10 random targets are also fitted => 'fits, not evidence'. The A4/S4 Weinberg grammar is exhausted for SEED purposes: tau-only = too rigid (s12^2 miss 15 sigma), gCP 4-parameter = too flexible (fits random data).
This is the clearest result so far and a genuine (negative) step forward: the census proves that within this grammar there is no member between 'falsified' and 'untestable'. Predictions of the survivors are archived (results/D1_stage3_gcp.json) for a future re-test when delta_CP and Sum m_nu are measured more precisely.

## 6. Phase 3 interim (2026-12-15, after K2.2, K1.3a, N05/N05b, adversarial review)
- K1 (lepton -> quark via common tau): quark-only tau census fails (0/599, chi2 5224): with n_i=1 rows the small CKM angles and delta are unreachable; literature models need 14-16 parameters for 22 observables and Model A's own joint fit is poor (chi2 20.3 for 4 dof). K1 closed for P_q=0; next gate (one extra coupling) not run.
- K2 (AS-Higgs): natural scale falsified (29 sigma); with free k_tr the result depends on the top mass (p=0.006 .. 0.0005 for Mt 173.34 .. 172.57): not robustly viable.
- Linked-constants hint (N05b GUT relations): weak, post hoc (p 0.15%-10% depending on window), downgraded.
- Review process worked: an adversarial sonnet reviewer found 2 high + 5 medium issues, all verified; corrections are in FINDINGS 'REVIEW RESPONSE'.
- Net: phase 3 so far = more closures + calibrated downgrades; still no candidate. The most valuable output is the reproducible negative map, not a positive claim.

## 7. Phase 3 conclusion (2026-12-15, ~2 h in)
Forward in method, not in physics: (i) the neutrino-sector census is now closed in the sense 'fits, not evidence' for P=3-4 and 'fails' for P=2; (ii) the quark link at P_q=0 fails by chi2~5e3; (iii) AS-Higgs at natural scale falsified, with a free scale not excluded; (iv) numerology/GUT-relation hints are weak and post hoc; (v) process: adversarial review caught 2 high + 5 medium issues, all fixed or disclosed.
Honest progress score: engine +++, closed hypothesis space ++, new positive physics 0. The question 'are all constants linked?' is NOT answered; what is established is that cheap, small-parameter modular grammars cannot demonstrate it with current data (they are either too rigid or too flexible). Next informative options: (a) held-out observables from future measurements (delta_CP, Sum m_nu, m_bb), (b) larger groups (A5) with P<N_obs, (c) models predicting the GUT common factor.
