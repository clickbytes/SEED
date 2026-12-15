"""N05 — same-generation down-quark/charged-lepton mass relations at the GUT scale (SU(5)/SO(10)-motivated: m_b/m_tau=1, Georgi-Jarlskog m_mu/m_s=3, m_d/m_e=3), a MECHANISM-motivated version of the owner's 'constants are linked' idea.
FROZEN SPEC (before running): inputs copied from sources/quark_benchmarks.md (haiku extraction, single extraction): Model A (tan beta=5, M_SUSY=10 TeV): m_b=0.965±0.011 GeV, m_s/m_b=0.0182±0.0010, m_d/m_s=0.0505±0.0062, m_tau=1.293±0.007 GeV, m_mu/m_tau=0.0588±0.0005, m_e/m_mu=0.00474±0.00004 (Eq. 3.6, 2409.15823);
Model B (tan beta=10): m_b=0.9682 GeV (no error given: use 1.1%), m_s/m_b=0.018241±0.001005, m_d/m_s=0.050523±0.006191, m_tau=1.30234 GeV (error 0.54% as A), m_mu/m_tau=0.05857±0.00047, m_e/m_mu=0.004737±0.00004.
Ratios R_b=m_b/m_tau (target 1), R_s=m_s/m_mu (target 1/3), R_d=m_d/m_e (target 3). Pull = (R-target)/sigma_R with sigma_R from error propagation (experimental/extrapolation errors only). Because SUSY/GUT threshold corrections are 10-30% and model-dependent, ALSO report pull with a 20% relative theory error added in quadrature.
Pass for a relation: |pull| < 3 with the 20% theory error. Look-elsewhere control: the set of simple targets {1/3, 1/2, 1, 2, 3, 6, 9} x 3 ratios x 2 data sets => probability that a random ratio (log-uniform over a factor 10 around observed) lies within 20% of ANY of these 7 targets (null hit rate); compare observed hits to null expectation.
No claim beyond arithmetic on these inputs.
"""
import numpy as np, json
sets = {
 "A_tb5": dict(mb=(0.965, 0.011), sb=(0.0182, 0.0010), ds=(0.0505, 0.0062), mt=(1.293, 0.007), mutau=(0.0588, 0.0005), emu=(0.00474, 0.00004)),
 "B_tb10": dict(mb=(0.9682, 0.9682*0.011), sb=(0.018241, 0.001005), ds=(0.050523, 0.006191), mt=(1.30234, 1.30234*0.0054), mutau=(0.05857, 0.00047), emu=(0.004737, 0.00004)),
}
def rel(p): return p[1]/p[0]
out = {}
targets = {"R_b": 1.0, "R_s": 1/3, "R_d": 3.0}
simple = np.array([1/3, 1/2, 1, 2, 3, 6, 9])
rng = np.random.default_rng(8); hits = 0; null_p = []
for name, d in sets.items():
    mb, mt = d["mb"][0], d["mt"][0]
    ms = d["sb"][0]*mb; md = d["ds"][0]*ms; mmu = d["mutau"][0]*mt; me = d["emu"][0]*mmu
    Rb = mb/mt; Rs = ms/mmu; Rd = md/me
    sRb = Rb*np.hypot(rel(d["mb"]), rel(d["mt"]))
    sRs = Rs*np.sqrt(rel(d["sb"])**2+rel(d["mb"])**2+rel(d["mutau"])**2+rel(d["mt"])**2)
    sRd = Rd*np.sqrt(rel(d["ds"])**2+rel(d["sb"])**2+rel(d["mb"])**2+rel(d["emu"])**2+rel(d["mutau"])**2+rel(d["mt"])**2+rel(d["ds"])**0*0)
    res = {}
    for (k, R, s) in (("R_b", Rb, sRb), ("R_s", Rs, sRs), ("R_d", Rd, sRd)):
        t = targets[k]; s20 = np.hypot(s, 0.2*R)
        res[k] = dict(value=float(R), sigma_exp=float(s), pull_exp=float((R-t)/s), pull_with_20pct=float((R-t)/s20), target=t)
        near = bool(np.any(np.abs(simple-R)/R < 0.2)); hits += near
        fake = R*np.exp(rng.uniform(-np.log(10), np.log(10), 200000)); null_p.append(float(np.mean(np.min(np.abs(simple[None, :]-fake[:, None])/fake[:, None], 1) < 0.2)))
        res[k]["within20pct_of_a_simple_number"] = near
    out[name] = res
out["observed_hits_simple"] = int(hits); out["null_expected_hits"] = float(np.sum(null_p)); out["note"] = "6 ratios (2 data sets x 3) are NOT independent: same GUT-scale inputs; null is per-ratio hit probability"
json.dump(out, open("results/N05_gut_mass_relations.json", "w"), indent=1); print(json.dumps(out, indent=1))
