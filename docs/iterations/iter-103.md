# Iteration 103 plan (2026-12-06): map of dependencies among constants, with closure

Owner's question: do the constants follow from one another? Node B of the goal graph.

For each relation in the ledger (`src/seed/ledger.py`), compute the child constant from its parents and compare with the child's own value. Two kinds, kept apart because they mean different things:

1. **Relations inside CODATA 2022** (Rydberg, Bohr radius, Hartree energy, classical electron radius, Compton wavelength, Bohr magneton, epsilon_0, mu_0, Stefan-Boltzmann, W/Z mass ratio and weak mixing angle). CODATA's least-squares adjustment imposes these relations, so they must close up to rounding. Expectation written now: every one closes to better than 0.1 of its stated uncertainty. A failure means my formula or reading is wrong, not physics.
2. **Relations between independent measurements** (values in `data/pdg-2024/values.md` and CODATA): alpha from the electron magnetic moment, from Rb recoil, from Cs recoil; M_W measured (with and without CDF II) against the SM prediction; the muon anomaly; the Koide relation with CODATA lepton masses (prediction of m_tau from m_e and m_mu). For each: the difference in units of the combined standard uncertainty (correlations ignored, stated). A relation **closes** if |difference| < 2 sigma, is **in tension** at 2-5 sigma, and **does not close** at 5 sigma or more. These thresholds are written before the numbers are computed.

Output: a table per relation and an updated dependency map (`docs/constants-map.md`) with each edge labelled: by construction, closes, tension, does not close, proposed (no theory).
