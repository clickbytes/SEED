"""V01 — validation of the census+D1 pipeline against the published benchmark D-W2 (arXiv:2012.13390, Table 3 W2 + Table 7 'D2-W2', values in sources/modular_benchmarks.md, cross-checked 33/33 by a second extraction).
FROZEN SPEC: model content A4, L~3 kL=2, E^c ~ (1, 1'', 1') with k'=2 (kE=0); neutrino M = g1*T(Y3^(4)) + g2*Y1^(4)*P1 + g3*Y1'^(4)*P2 with P1=[[1,0,0],[0,0,1],[0,1,0]], P2=[[0,0,1],[0,1,0],[1,0,0]].
Weight-4 forms and the triplet contraction T(Y) = [[2Y1,-Y3,-Y2],[-Y3,2Y2,-Y1],[-Y2,-Y1,2Y3]] are written FROM MEMORY (Feruglio 1706.08749 conventions) => they are a hypothesis; check (a): the matrix must lie in the census invariant space for this model (projection residual < 1e-8).
Check (b): at tau=0.06026+1.01109i, g2/g1=14.03290, g3/g1=1.14817 (real), the D1 pipeline (charged-lepton weights solved to the mass ratios, NO) must give sin^2 th12=0.30933, th13=0.02242, th23=0.52707, delta/pi=1.09701, r=0.02906 within 2% relative (delta within 0.03 pi).
 Expected differences: paper uses charged-lepton ratios from Antusch-Maurer at high scale (m_e/m_mu=0.00474, m_mu/m_tau=0.0585x) while D1 uses pole masses -> run BOTH (D1 constants and paper ratios). Also the paper may use a conjugate convention -> also report the result for tau -> -conj(tau) image.
PASS if (a) and (b) hold for at least one convention, with which one stated.
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, json
import census_modular as C, D1_stage1_fit as D, modular_a4 as MA
ms = C.build_models()
cand = [m for m in ms if m["group"] == "A4" and m["RL"] == "3" and m["kL"] == 2 and sorted((e[0], e[1]) for e in m["e"]) == sorted([("1", 0), ("1''", 0), ("1'", 0)])]
print("census matches:", [m["id"] for m in cand])
m = cand[0]
def Y2(tau):
    y = np.array(MA.Y_eta(np.atleast_1d(tau)) if hasattr(MA, "Y_eta") else MA.Y_forms(np.atleast_1d(tau)))
    return y
def Mpaper(tau, g):
    Y1, Y2_, Y3 = Y2(tau)
    T4 = (Y1**2-Y2_*Y3, Y3**2-Y1*Y2_, Y2_**2-Y1*Y3); Y14 = Y1**2+2*Y2_*Y3; Y1p4 = Y3**2+2*Y1*Y2_
    a, b, c = T4
    Tm = np.stack([np.stack([2*a, -c, -b], -1), np.stack([-c, 2*b, -a], -1), np.stack([-b, -a, 2*c], -1)], -2)
    P1 = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]); P2 = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
    return g[0]*Tm+g[1]*Y14[:, None, None]*P1+g[2]*Y1p4[:, None, None]*P2
tau0 = 0.06026+1.01109j; g = np.array([1.0, 14.03290, 1.14817])
# (a) projection onto census space at random taus
rng = np.random.default_rng(1); ts = rng.uniform(-.5, .5, 6)+1j*rng.uniform(.9, 2, 6)
Bs = np.stack([m["M_nu"](ts, np.eye(3)[k]) for k in range(3)], 0)        # (3,N,3,3)
resid = []
for k in range(3):
    Mp = Mpaper(ts, np.eye(3)[k])
    A = Bs.transpose(1, 2, 3, 0).reshape(-1, 3); y = Mp.reshape(-1)
    x, *_ = np.linalg.lstsq(A, y, rcond=None); resid.append(float(np.linalg.norm(A@x-y)/np.linalg.norm(y)))
print("(a) relative projection residuals of paper structures onto census space:", resid)
paper = {"s12": 0.30933, "s13": 0.02242, "s23": 0.52707, "delta": 1.09701*180, "r": 0.02906}
out = {"census_id": m["id"], "proj_resid": resid, "runs": []}
_SAVED = (D.ME, D.MMU, D.MTAU, D.S2T, D.S3T)
def run(tau, label, ratios=None):
    D.ME, D.MMU, D.MTAU, D.S2T, D.S3T = _SAVED     # reset to pole ratios each run (fix 2026-12-15: import side effect polluted D1 stage 3)
    if ratios is not None:
        D.ME, D.MMU, D.MTAU = ratios
        _e = np.array(ratios)**2; D.S2T = (_e[0]*_e[1]+_e[0]*_e[2]+_e[1]*_e[2])/_e.sum()**2; D.S3T = _e.prod()/_e.sum()**3
    mm = dict(m); mm["M_nu"] = lambda taus, _c: Mpaper(taus, g)
    res, nr = D.obs_all(mm, np.array([tau]))
    ob = res[0]["obs"][0]   # (NB,5) s13,s12,s23,r,delta
    rows = []
    for b in range(ob.shape[0]):
        if not np.all(np.isfinite(ob[b])): continue
        o = dict(zip(D.KEYS, ob[b])); dev = max(abs(o[k]/paper[k]-1) for k in ("s12", "s13", "s23", "r")); dd = abs(((o["delta"]-paper["delta"]+180) % 360)-180)
        rows.append({"branch": b, **{k: float(v) for k, v in o.items()}, "max_rel_dev": float(dev), "ddelta_deg": float(dd)})
    best = min(rows, key=lambda r: r["max_rel_dev"]+r["ddelta_deg"]/180) if rows else None
    out["runs"].append({"label": label, "best": best, "n_branches": len(rows)}); print(label, best)
run(tau0, "pole-ratios tau")
run(-tau0.conjugate(), "pole-ratios -conj(tau)")
r_ = (0.00474*0.05857, 0.05857, 1.0)
run(tau0, "paper-ratios tau", r_)
run(-tau0.conjugate(), "paper-ratios -conj(tau)", r_)
ok_a = max(resid) < 1e-8
ok_b = any(r["best"] and r["best"]["max_rel_dev"] < 0.02 and r["best"]["ddelta_deg"] < 0.03*180 for r in out["runs"])
out["PASS_a"] = ok_a; out["PASS_b"] = ok_b; print("PASS (a)", ok_a, "(b)", ok_b)
json.dump(out, open(os.path.join(HERE, "..", "results", "V01_benchmark_W2.json"), "w"), indent=1)
D.ME, D.MMU, D.MTAU, D.S2T, D.S3T = _SAVED   # restore on exit
