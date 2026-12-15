"""census_dedupe — equivalence classes of census models by a physical fingerprint (FROZEN before running):
v2 (after a first run showed the unit-coupling fingerprint is not invariant under tau-dependent row rescalings, which the charged-lepton solver absorbs): PROJECTIVE fingerprint =
 per tau, the sorted rank-1 projectors r_i r_i^dag/|r_i|^2 of each e^c row (unit couplings within a row) and the normalised, phase-fixed M_nu; first-run definition kept below for the record:
fingerprint(v1) = rounded (8 digits) sorted singular values of M_nu(tau, c) and of M_e(tau, unit couplings) and sorted |entries| of U_e^dag U_nu (Takagi, unit couplings)
at 3 fixed taus and 2 fixed random coupling vectors; models with identical fingerprints are counted once. Unit e^c couplings only (charged weights NOT solved) => a necessary-condition fingerprint;
two models with the same fingerprint are 'probably equivalent' (relabelling), different fingerprints => certainly different.
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, census_modular as C, a4_lepton_model as A4L
ms = C.build_models(); taus = np.array([0.11+1.13j, -0.27+1.41j, 0.38+1.02j]); rng = np.random.default_rng(4)
cs = {n: [rng.normal(size=n)+1j*rng.normal(size=n) for _ in range(2)] for n in (1, 2, 3, 4, 5, 6)}
def fp(m):
    out = []
    for c in cs[m["n_nu"]]:
        Mn = m["M_nu"](taus, c); Me = m["M_e"](taus, [np.ones(e[2]) for e in m["e"]])
        for k in range(len(taus)):
            M = Mn[k]/np.linalg.norm(Mn[k]); i = np.argmax(np.abs(M)); M = M*np.exp(-1j*np.angle(M.flat[i]))
            out += list(np.round(np.abs(M).ravel(), 6))
            prj = sorted(tuple(np.round(np.abs(np.outer(r, r.conj())/np.vdot(r, r)).ravel(), 6)) for r in Me[k])
            out += [x for t in prj for x in t]
    return tuple(out)
def fp_v1(m):
    out = []
    for c in cs[m["n_nu"]]:
        Mn = m["M_nu"](taus, c); Me = m["M_e"](taus, [np.ones(e[2]) for e in m["e"]])
        for k in range(len(taus)):
            sn = np.linalg.svd(Mn[k], compute_uv=False); se = np.linalg.svd(Me[k], compute_uv=False)
            H = Me[k].conj().T@Me[k]; _, Ue = np.linalg.eigh(H); _, Un = np.linalg.eigh(Mn[k].conj().T@Mn[k])
            U = np.abs(Ue.conj().T@Un)
            out += list(np.round(sn/sn.max(), 6))+list(np.round(se/se.max(), 6))+sorted(np.round(U.ravel(), 5))
    return tuple(out)
cls = {}
for m in ms: cls.setdefault(fp(m), []).append(m["id"])
groups = list(cls.values())
summary = {}
for g in ("A4", "S4"):
    gm = [m for m in ms if m["group"] == g]; ids = {m["id"] for m in gm}
    summary[g] = dict(models=len(gm), classes=sum(1 for v in groups if v[0] in ids),
                      by_Pnet={str(p): dict(models=sum(1 for m in gm if m["P_net"] == p), classes=len({fp(m) for m in gm if m["P_net"] == p})) for p in sorted({m["P_net"] for m in gm})})
json.dump(dict(summary=summary, classes=[v for v in groups if len(v) > 1]), open(os.path.join(HERE, "..", "results", "census_dedupe.json"), "w"), indent=1)
print(json.dumps(summary, indent=1)); print("multi-member classes:", sum(len(v) > 1 for v in groups))
