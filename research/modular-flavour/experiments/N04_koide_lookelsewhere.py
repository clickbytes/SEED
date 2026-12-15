"""N04 — look-elsewhere correction for Koide: how many 'Koide-like' formula/rational pairs would a random mass triple satisfy?
FROZEN SPEC: family F = {f_{a,b}(m) = sum m^a / (sum m^b)^(a/b) : (a,b) in {(1,1/2),(1,1/3),(1,2/3),(1/2,1),(1/2,1/3),(2,1),(2,1/2),(3/2,1/2),(1,3/2)}} (9 formulas, chosen BEFORE running;
 Koide = (1,1/2)); targets r = p/q with 1<=p,q<=6 reduced, within f's attainable range. For a triple m, hits = #{(formula, r): |f-r| <= 3 sigma_f} with sigma_f from the tau-mass error (leptons) and
 SAME relative window for nulls (nulls: log-ratios uniform within a factor 10 of observed, 2e5 draws; window width = |f(m_tau+0.09)-f(m_tau)|*3 evaluated per null draw). Observed hits for leptons vs null distribution.
Report: observed hits, null mean, P(null hits >= observed hits) and also the P that the Koide formula itself (1,1/2) hits 2/3 (same as N02). Honest note: formula set and rational set are my choices; a bigger family lowers the significance.
"""
import numpy as np, itertools, math, json
rng = np.random.default_rng(21)
F = [(1, .5), (1, 1/3), (1, 2/3), (.5, 1), (.5, 1/3), (2, 1), (2, .5), (1.5, .5), (1, 1.5)]
R = sorted({p/q for p in range(1, 7) for q in range(1, 7) if math.gcd(p, q) == 1})
def f(m, a, b): return (m**a).sum(-1)/((m**b).sum(-1))**(a/b)
def hits(m, dm3):
    n = 0; names = []
    for a, b in F:
        v = f(m, a, b); m2 = m.copy(); m2[..., 2] += dm3; s = np.abs(f(m2, a, b)-v)
        for r in R:
            n += (np.abs(v-r) <= 3*s)
    return n
mo = np.array([0.51099895, 105.6583755, 1776.93]); obs = int(hits(mo, 0.09))
N = 200_000; x1, x2 = np.log(mo[1]/mo[0]), np.log(mo[2]/mo[1]); w = np.log(10)
a = rng.uniform(x1-w, x1+w, N); b = rng.uniform(x2-w, x2+w, N)
M = np.stack([np.ones(N), np.exp(a), np.exp(a+b)], -1)*mo[0]
dm3 = 0.09/mo[2]*M[:, 2]
cnt = np.zeros(N, int)
for aa, bb in F:
    v = f(M, aa, bb); M2 = M.copy(); M2[:, 2] += dm3; s = np.abs(f(M2, aa, bb)-v)
    for r in R: cnt += (np.abs(v-r) <= 3*s)
out = {"formulas": len(F), "rationals": len(R), "observed_hits": obs, "null_mean_hits": float(cnt.mean()), "P_null_ge_obs": float(np.mean(cnt >= obs)), "P_null_any_hit": float(np.mean(cnt >= 1)),
       "hit_list_observed": [(a_, b_, r) for a_, b_ in F for r in R if abs(f(mo, a_, b_)-r) <= 3*abs(f(mo+np.array([0, 0, 0.09]), a_, b_)-f(mo, a_, b_))]}
json.dump(out, open("results/N04_koide_lookelsewhere.json", "w"), indent=1); print(json.dumps(out, indent=1))
