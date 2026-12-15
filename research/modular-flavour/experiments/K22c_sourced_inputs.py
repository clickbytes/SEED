"""K2.2c — Higgs criticality (FOUNDATION forms) with SOURCED inputs only (fix item 10 of FIXLIST.md; replaces the memory-typed inputs of K22/K22b).
Inputs (source: clickbytes/SEED data/pdg-2024/values.md, read 2026-12-06 from PDG 2024): alpha_s(MZ) = 0.1180 ± 0.0009; M_t direct (MC mass) = 172.57 ± 0.29 GeV; M_t pole from cross-section = 172.4 ± 0.7 GeV;
M_W (no CDF II) = 80.3692 GeV. M_h = 125.20 ± 0.11 GeV (the lab's value, used in SEED iterations 134-164, e.g. experiments/2026-12-07-iter134). Machinery unchanged: R08F linearised (Buttazzo) matching + R08F2 3-loop running.
FROZEN SPEC (before running): forms (as in SEED docs/foundation.md):
 F1-end: lambda(M_Pl=1.22e19)=0 -> critical M_t at M_h=125.20 (compare SEED E1 170.97 ± 0.48).
 F1+F2-end: lambda=beta=0 at M_Pl -> (Mt*, Mh*) (compare SEED lambda-verdict.md: Mh = 131.97).
 Tangency (lambda=beta=0 at a free scale mu*): 1 net relation; chi2 (1 dof) over (Mt, Mh, alpha_s) with alpha_s either FIXED at 0.1180 or a NUISANCE (prior 0.1180±0.0009), for Mt scenarios:
   T1 172.57 ± 0.29 (direct, exp only); T2 172.57 ± hypot(0.29, 0.5) (+0.5 GeV MC-vs-pole definition, SEED uncertainty-sources kind 2); T3 172.4 ± 0.7 (pole from cross-section).
 Report chi2_min, mu*, alpha_s at the minimum, Mt* and Mh*. Viability (frozen, as K22b): chi2 <= 9 (1 dof). Numbers are reported as a function of the scenario; no single verdict.
"""
import sys, os, json
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from scipy.optimize import fsolve, minimize, minimize_scalar, brentq
from multiprocessing import Pool
import R08F_foundation_higgs_criticality as R1
import R08F2_foundation_3loop as F
_init0 = R1.init
AS0, SAS, MH, SMH, MW, MPL = 0.1180, 0.0009, 125.20, 0.11, 80.3692, 1.22e19
def setin(a3): R1.init = lambda Mt, Mh, a3_=a3, **kw: _init0(Mt, Mh, a3=a3_, MW=MW)
def crit_pair(mu, a3, guess):
    setin(a3)
    try:
        r, info, ier, msg = fsolve(lambda p: [F.at(p[0], p[1], mu, 3)[0][6], F.at(p[0], p[1], mu, 3)[1]], guess, full_output=True, xtol=1e-11); return r, ier == 1
    finally: R1.init = _init0
def f1_mt(a3=AS0):
    setin(a3)
    try: return brentq(lambda mt: F.at(mt, MH, MPL, 3)[0][6], 168, 176, xtol=1e-6)
    finally: R1.init = _init0
SC = {"T1": (172.57, 0.29), "T2": (172.57, float(np.hypot(0.29, 0.5))), "T3": (172.4, 0.7)}
def task(args):
    name, mode = args; mt, st = SC[name]; g = [171.1, 125.2]
    def chi(lk, a3):
        r, ok = crit_pair(10**lk, a3, g)
        if not ok: return 1e6, r
        g[:] = r; return ((r[0]-mt)/st)**2+((r[1]-MH)/SMH)**2+((a3-AS0)/SAS)**2*(mode == "nuis"), r
    if mode == "fixed":
        m = minimize_scalar(lambda lk: chi(lk, AS0)[0], bounds=(16.8, 18.6), method="bounded", options=dict(xatol=1e-4)); lk, a3 = m.x, AS0
    else:
        m = min((minimize(lambda v: chi(v[0], v[1])[0] if 16.8 < v[0] < 18.6 else 1e6, x0, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-5, maxiter=200)) for x0 in ([17.6, 0.1180], [17.5, 0.1190], [17.8, 0.1172])), key=lambda r: r.fun); lk, a3 = m.x
    c, r = chi(lk, a3)
    return dict(scenario=name, alpha_s_mode=mode, Mt=mt, sMt=st, chi2_min=float(c), mu_star=float(10**lk), alpha_s=float(a3), Mt_star=float(r[0]), Mh_star=float(r[1]), viable=bool(c <= 9))
if __name__ == "__main__":
    jobs = [(n, m) for n in SC for m in ("fixed", "nuis")]
    with Pool(len(jobs)+2) as p:
        ff = p.apply_async(f1_mt); fe = p.apply_async(crit_pair, (MPL, AS0, [174.4, 132.0])); res = p.map(task, jobs, chunksize=1); f1 = ff.get(); f12 = fe.get()
    out = dict(spec=__doc__, F1_end_critical_Mt=f1, F1F2_end_pair=dict(Mt=float(f12[0][0]), Mh=float(f12[0][1]), ok=f12[1]), tangency=res)
    json.dump(out, open(os.path.join(HERE, "..", "results", "K22c_sourced_inputs.json"), "w"), indent=1)
    print("F1-end critical Mt", round(f1, 3), "| F1+F2-end pair", np.round(f12[0], 2))
    for r in res: print(r["scenario"], r["alpha_s_mode"], "chi2=%.2f" % r["chi2_min"], "mu*=%.2e" % r["mu_star"], "as=%.4f" % r["alpha_s"], "Mt*=%.2f Mh*=%.2f" % (r["Mt_star"], r["Mh_star"]))
