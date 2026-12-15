# F01 FROZEN SPEC (not yet run) — can information-theoretic postulates reproduce the Tsirelson bound? (branch F, bandit's next pick)

Date frozen: 2026-12-14, before any code exists.
Hypothesis: the quantum bound on CHSH (2*sqrt2) is recovered from (a) positivity of the NPA hierarchy level 1 (= quantum-correlation set outer approximation) and, separately, (b) the information-causality (IC) condition for 1-bit
  communication, evaluated numerically on the PR-box-noise family p_eta(ab|xy) = eta*PR + (1-eta)*uniform: the maximal eta allowed by (a) and by (b) should both equal 1/sqrt2 (CHSH = 2*sqrt2).
Inputs: 2-party, 2-input, 2-output no-signalling boxes only. Tools: numpy/scipy; an SDP solver (cvxpy+SCS in the venv, to be installed) for (a); for (b) the IC inequality in its known form for two-bit boxes with the declared coding protocol of Pawlowski et al. 2009
  (must be copied VERBATIM from the paper by a haiku extraction before implementing; no memory).
Controls: (i) the classical set (local deterministic points) must give CHSH<=2 via LP; (ii) the full NS polytope must reach 4 (PR box); (iii) a separate random quantum strategy (random 2-qubit state + random projective measurements) must satisfy CHSH<=2.828 and
  NPA feasibility (instrument check).
Pass: eta*_NPA = 1/sqrt2 within 1e-6 AND eta*_IC within 1e-3 of 1/sqrt2 OR a precisely quantified gap (reported either way; a gap is a scientific result, not a failure).
Fail: control (i)-(iii) fails => instrument invalid, no conclusion.
Value for SEED: establishes whether 'physical principles' (information-theoretic) can substitute for postulating the Hilbert space — evidence for/against reconstruction branch F01, priority 9.0, maturity 0 -> 2. Budget: <= 10 min CPU, 1 model of boxes (no model selection).
Requires: haiku extraction of the IC inequality; sonnet implementation with the controls above; coordinator independent check of the SDP value (analytic Tsirelson 2*sqrt2).
