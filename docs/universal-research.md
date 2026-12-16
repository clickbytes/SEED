# Universal SEED programme — scope and research priorities

Decision (2026-12-14): investigate a minimal independently specified generative structure for observed reality. Existence and uniqueness are open. FOUNDATION remains an optional, testable Higgs-sector boundary hypothesis, not a prerequisite for all candidates.

- SEED-I: derive previously independent physical parameters.
- SEED-II: derive parameters and effective law structure.
- SEED-III: account for geometry, admissible states and cosmological evolution, including probabilistic histories where appropriate.
- Compare one-root, multiple-root and ordinary sector-specific baselines. Do not equate compression with physical truth.
- Count structure, field content, representations, rules, fitted parameters and precision, boundary/initial states, decoder, observation map, residuals and model-selection cost under a declared coding grammar. Do not claim exact Kolmogorov complexity.
- Preserve the existing numerical-seed protocol and all frozen predictions; extensions require their own frozen gates.

## Research graph

Priorities (0–10) are initial engineering judgments, not probabilities or evidence scores.

| Branch | Priority | Next executable test |
|---|---:|---|
| A consistency / mathematical necessity | 9.0 | symbolic anomaly and representation constraints; identify assumptions and remaining solution dimension |
| B dynamics / UV | 8.5 | RG invariants and reduction equations; independent gravity corrections; no arbitrary H0 rescue |
| C particle symmetry | 8.5 | reproduce modular A4/S4/A5 neutrino models; count normalization and fit inputs. **Status 2026-12-15:** A4 and S4 done in an imported run, negative with controls, reported and pending the import gate ([modular-flavour-phase3.md](modular-flavour-phase3.md), [modular-flavour-results-pending.md](modular-flavour-results-pending.md)); the quark result is quark-only, the lepton-quark link was not tested; FOUNDATION forms stay an open path; A5 not run; reproduction in this repository and the SEED-G dependency audit pending |
| D geometry / spectra | 7.5 | compare justified operators with matched complexity baselines |
| E cosmology / selection | 7.5 | test baryogenesis from surviving flavour models; count reheating, washout and heavy masses |
| F quantum information | 7.0 | reconstruct scoped quantum structures from explicit axioms |
| G recursion / multiscale | 5.5 | derive continuum limits and discriminating observables |
| H unmotivated numerical patterns | 2.0 | keep closed absent a justified mechanism and fresh tests |

```mermaid
flowchart TD
 A[Consistency] --> C[Particle symmetries]
 A --> B[UV dynamics]
 C --> E[Neutrinos and baryogenesis]
 C --> D[Spectral structures]
 B --> E
 F[Quantum information] --> D
 G[Recursive structures] --> D
 B --> S[Candidate comparison]
 C --> S
 D --> S
 E --> S
 H[Numerical patterns: low priority] -. mechanism required .-> S
 S --> T[Independent predictions and full cost]
 T --> U[One root / multiple roots / unresolved]
```

Priority sequence: independent-input inventory -> symbolic consistency audit -> modular neutrino reproduction -> held-out observables -> conditional leptogenesis -> cross-sector comparisons. Parallel work on RG and spectral controls is permitted. Preserve old plan nodes and prediction IDs. The isolated agent may use adaptive graph search or a bandit to select experiments, rewarding valid falsification as well as predictions; no policy score is scientific evidence. Do not require a research-boilerplate installation in the isolated workspace.

Completion: distinguish conditional mechanism, partial solution, failed scoped test, awaiting measurement, underdetermined, and resource exhaustion. A universal solution requires an explicit generator, fully accounted inputs, robust cross-sector novel predictions and independent empirical confirmation. Do not infer completion from finite search.

### Related external research intake (2026-12-15)

[Middle Ground / Pressure research note](middle-ground-static-representation.md): exploratory external evidence, constraints, negative results and proposed follow-up; no new native claim or completed gate.

### Cross-cutting PSS branch (2026-12-16; proposed)

[Physical Sector Separation](physical-sector-separation.md) specifies PSS-01–09: inventory distinct information roles, audit the original parameter basis, compare one-root/multiple-root/hierarchical generators and test held-out predictions with full decoder cost. This is not a change to existing sealed predictions, live node statuses or FOUNDATION. No experiment is completed by this addition.
