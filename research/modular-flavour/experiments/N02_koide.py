"""N02 — Koide relation Q=(m1+m2+m3)/(sqrt m1+sqrt m2+sqrt m3)^2 = 2/3 for charged leptons: significance vs look-elsewhere null.
FROZEN SPEC (before running). Masses (MeV, from memory of PDG/CODATA 2024, NOT re-verified): e 0.51099895000(15); mu 105.6583755(23); tau 1776.93 +- 0.09.
Statistic: delta = |Q - 2/3|; sigma_Q propagated from the tau mass error (e, mu errors negligible).
Null N: random triples with the SAME hierarchy scale: ln(m_mu/m_e) and ln(m_tau/m_mu) each drawn uniformly in [x-ln10, x+ln10] around the observed values (i.e. a factor 10 either side), 2e6 draws. p = P(|Q-2/3| <= delta_obs).
Also N': both log-ratios uniform in [0, 10] (wide generic hierarchies), p'.
Prediction: Koide agreement (delta of order 1e-5 relative or less) is highly improbable under null (p < 1e-3) i.e. the relation is NOT a generic accident of hierarchical masses; BUT it is a single post-hoc relation selected among many conceivable ones (look-elsewhere over formulas not corrected here),
and quark sets must NOT satisfy it (Q_up, Q_down far from 2/3) => it's not a universal law of mass triples. Report 'significant against this null' vs 'not' only; no claim of mechanism.
"""
import numpy as np, json
rng = np.random.default_rng(11)
me, mm, mt, smt = 0.51099895, 105.6583755, 1776.93, 0.09
Q = lambda a, b, c: (a+b+c)/(np.sqrt(a)+np.sqrt(b)+np.sqrt(c))**2
q0 = Q(me, mm, mt); dq = abs(q0-2/3)
sig = abs(Q(me, mm, mt+smt)-q0)
x1, x2 = np.log(mm/me), np.log(mt/mm)
N = 2_000_000; w = np.log(10)
a = rng.uniform(x1-w, x1+w, N); b = rng.uniform(x2-w, x2+w, N)
Qn = Q(1.0, np.exp(a), np.exp(a+b)); p = float(np.mean(np.abs(Qn-2/3) <= dq))
a2 = rng.uniform(0, 10, N); b2 = rng.uniform(0, 10, N); Qn2 = Q(1.0, np.exp(a2), np.exp(a2+b2)); p2 = float(np.mean(np.abs(Qn2-2/3) <= dq))
quarks = {"up": (2.16, 1270.0, 172570.0), "down": (4.70, 93.5, 4183.0), "neutral_ref_none": None}
out = {"Q_lepton": float(q0), "delta": float(dq), "sigma_Q": float(sig), "delta_in_sigma": float(dq/sig), "p_null_factor10": p, "p_null_wide": p2,
       "Q_up": float(Q(*quarks["up"])), "Q_down": float(Q(*quarks["down"]))}
json.dump(out, open("results/N02_koide.json", "w"), indent=1); print(json.dumps(out, indent=1))
