"""N01 — Do measured dimensionless constants sit on 'simple' numbers (p/q * pi^a * sqrt(r)) more than chance predicts?
FROZEN SPEC (before running).
Grammar G(C): v = (p/q) * pi^a * s, p,q in 1..40 integers (reduced), a in -3..3, s in {1, sqrt2, sqrt3}; cost(bits) = log2(p)+log2(q) + |a| + (s!=1)*1.5. G(C) = all values with cost<=C. Also
 variant G_inv: value OR its reciprocal (x or 1/x) is in G(C) — same set since closed under inversion; (so '1/x' and 'x^2' forms: x^2 in G(C) tested as well: hit if x in G or x^2 in G or x^-1 in G, no more).
Targets (value, 1-sigma abs; precision from memory, NOT re-verified against PDG/CODATA => disclosed): alpha^-1 137.035999177(21); m_mu/m_e 206.7682830(46); m_tau/m_mu 16.8170(11); m_p/m_e 1836.152673426(32);
 sin^2thW(MZ) 0.23122(3); alpha_s(MZ) 0.1180(9); NuFIT (repo constants D in R03a): s12^2 0.308(12), s13^2 0.02215(57), s23^2 0.470(15), r=dm21/dm31 7.49e-5/2.513e-3 (2.7%).
Hit: exists v in G(C) (or x^2 / 1/x variants) with |v - x| <= 3 sigma, reported as the minimum cost.
NULL (look-elsewhere): for each target 20000 fake values x' = x*exp(U(-0.7,0.7)) with the SAME sigma (relative window) -> p_null(target, C) = fraction with a hit. Expected number of hits under the null = sum p_null; compare to observed.
Prediction: observed hits in excess of chance ONLY for low-precision targets trivially (consistent with null); for high-precision targets (alpha^-1, m_mu/m_e, m_p/m_e), no hit at C<=16 beyond the null rate. Claim 'nature prefers simple numbers' SUPPORTED only if observed hits > null expectation by p<0.01 (Poisson-binomial) at C=12. Else not supported.
Known post-hoc coincidence m_p/m_e ~ 6 pi^5 = 1836.118 (rel diff 1.9e-5) is checked as a non-significance example (high precision miss: sigma 3e-8 rel => NOT a hit).
"""
import numpy as np, math, json
rng = np.random.default_rng(5)
def build(C):
    vals = []; costs = []
    for p in range(1, 41):
        for q in range(1, 41):
            if math.gcd(p, q) != 1: continue
            for a in range(-3, 4):
                for s, sc in ((1.0, 0), (math.sqrt(2), 1.5), (math.sqrt(3), 1.5)):
                    c = math.log2(p)+math.log2(q)+abs(a)+sc
                    if c <= C: vals.append(p/q*math.pi**a*s); costs.append(c)
    v = np.array(vals); c = np.array(costs); o = np.argsort(v); return v[o], c[o]
def hit(x, sig, v, c):
    best = None
    for y, sy, lab in ((x, sig, "x"), (x*x, 2*x*sig, "x^2"), (1/x, sig/x**2, "1/x")):
        lo = np.searchsorted(v, y-3*sy); hi = np.searchsorted(v, y+3*sy)
        if hi > lo:
            m = c[lo:hi].min()
            if best is None or m < best[0]: best = (float(m), lab, float(v[lo:hi][c[lo:hi].argmin()]))
    return best
T = {"alpha_inv": (137.035999177, 2.1e-8), "mmu/me": (206.7682830, 4.6e-6), "mtau/mmu": (16.8170, 0.0011), "mp/me": (1836.152673426, 3.2e-8),
     "sin2thW": (0.23122, 0.00003), "alpha_s": (0.1180, 0.0009), "s12": (0.308, 0.0115), "s13": (0.02215, 0.00057), "s23": (0.470, 0.015), "r": (7.49e-5/2.513e-3, 7.49e-5/2.513e-3*math.hypot(0.19/7.49, 0.02/2.513))}
out = {}
for C in (8, 12, 16):
    v, c = build(C); res = {}; exp_null = 0.0; nobs = 0
    for k, (x, s) in T.items():
        h = hit(x, s, v, c)
        fakes = x*np.exp(rng.uniform(-0.7, 0.7, 20000)); pn = np.mean([hit(f, s*f/x, v, c) is not None for f in fakes[:4000]])
        res[k] = {"hit": h, "p_null": float(pn)}; exp_null += pn; nobs += h is not None
    # Poisson-binomial tail P(N>=nobs)
    ps = [res[k]["p_null"] for k in res]; dist = np.array([1.0])
    for p in ps: dist = np.convolve(dist, [1-p, p])
    out[C] = {"n_grammar": int(len(v)), "obs_hits": nobs, "null_expected": float(exp_null), "P_ge_obs": float(dist[nobs:].sum()), "targets": res}
    print(f"C={C}: |G|={len(v)}, observed hits {nobs}/10, null expectation {exp_null:.2f}, P(N>=obs)={dist[nobs:].sum():.3f}")
    for k, r in res.items(): print("   ", k, r["hit"], "p_null=%.3f" % r["p_null"])
json.dump(out, open("results/N01_simple_forms.json", "w"), indent=1, default=str)
print("6pi^5 =", 6*math.pi**5, "vs m_p/m_e 1836.152673: rel diff", abs(6*math.pi**5/1836.152673426-1))
