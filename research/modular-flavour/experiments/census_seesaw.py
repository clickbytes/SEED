"""census_seesaw.py -- type-I see-saw extension of the Weinberg census, GROUP A4 ONLY (S4 later). Reuses census_modular (form spaces, irreps,
invariants, build_models) and gcp_basis (antilinear map / real basis). Run from SEED/:  .venv/bin/python experiments/census_seesaw.py -> results/census_seesaw.json

CONVENTIONS (census conventions kept: Y_k(gamma tau)=(c tau+d)^k rho_k Y_k, fields psi(gamma tau)=(c tau+d)^{-k_psi} rho_psi psi, R^T W = W)
 W_D = Hu (N^c L)_inv Y_{kD},  kD = kN+kL (even, >=0; kD=0 => constant form).   M_D[i_N, j_L] = sum_m cD_m sum_a WD^m_{i j a} Y_a(tau)   (rows N^c, cols L)
 W_M = Lambda (N^c N^c)_inv Y_{kM}, kM = 2 kN.                                  M_R[i,j] = sum_m cM_m sum_a WM^m_{i j a} Y_a(tau), symmetric N x N
 M_nu = - M_D^T M_R^{-1} M_D  (3x3 symmetric, L basis; same role/convention as census Weinberg M_nu, L L).
 COVARIANCE LAW (derived from R^T W = W, rho unitary):  M_D(g tau) = (c tau+d)^kD conj(rho_N) M_D(tau) rho_L^dag ;  M_R(g tau) = (c tau+d)^kM conj(rho_N) M_R rho_N^dag ;
   M_nu(g tau) = (c tau+d)^{2 kL} conj(rho_L) M_nu(tau) rho_L^dag   [= census Weinberg law, since 2kD-kM = 2kL].  S: tau->-1/tau, (c tau+d)=tau ; T: factor 1.
 N^c options: '3' (triplet) and 'S' = three singlets (1,1',1'') all of weight kN (cheap, via embedded row/pair invariants; M_R[i,j]!=0 only if r_i r_j * form-rep contains 1).
 Charged leptons: census rows exactly (charged_structures(kL) = census A4 RL=3 models of that kL with all n_i=1); M_e unchanged.
 PARAMETER COUNT: overall scales of M_D, M_R cancel into ONE overall nu mass scale (absorbed by Dm31^2).  Real params under gCP (X=1 on N and L, couplings real):
   P_real_gCP = 2 (tau) + (n_D-1) + (n_M-1).  Complex couplings: P_complex = 2 + 2(n_D-1) + 2(n_M-1) (overall complex scale dropped; one overall phase also unobservable
   only for the neutrino sector alone, not subtracted).  Charged-lepton row couplings (n_i=1: moduli solved from m_e/m_mu, m_mu/m_tau) add 0 free parameters, as in D1.
 gCP-clean: conj(B_k(-conj tau)) in span B_j(tau) separately for D and M (residual<1e-9, A conj A=1, real fixed space dim == n).  PREDICTIVE: clean and P_real_gCP <= 4.
 VALIDATION (b): arXiv:2012.13390 (Yao-Lu-Ding) Table 3 model S2 (kL=-1,kN=1: M_D=g_D vu P1, M_N=g_M Lambda T(Y3^(2))), charged lepton model D5 (k'=(4,6,8), l=(0,1,1)),
   Table 7 column D5-S2: tau=-0.17648+1.12772i, beta1/alpha=69.56803, beta2/alpha=158.37007, gamma1/alpha=3.93725e3, gamma2/alpha=-1.61631e3.
   Paper targets (Table 7): s12^2=0.31005, s13^2=0.02237, s23^2=0.56302, delta/pi=1.33116, Dm21/Dm31=0.02924. PASS: angles and r within 2%, delta within 3 deg.
   (S2 is the see-saw model with the fewest couplings: g^D, g^M only => 0 neutrino ratios.)  Nothing is tuned.
"""
import sys, os, json, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import census_modular as C
import gcp_basis as GB

W3 = np.exp(2j*np.pi/3)
RNG = np.random.default_rng(7)
G = "A4"


def _rk(k): fs = C.space(G, k); return fs, (fs.rhoS, fs.rhoT)


def _embed_D(irr, RN, kL, kD):
    """returns WD (n,3,3,d), fs for kD."""
    fs, rk = _rk(kD)
    if RN == "3":
        return C.invariants([irr["3"], irr["3"]], rk), fs
    out = []
    for i, r in enumerate(("1", "1'", "1''")):
        w = C.invariants([irr[r], irr["3"]], rk)[:, 0]       # (n,3,d)
        for t in w:
            E = np.zeros((3, 3, fs.dim), complex); E[i] = t; out.append(E)
    return (np.array(out) if out else np.zeros((0, 3, 3, fs.dim), complex)), fs


def _embed_M(irr, RN, kM):
    fs, rk = _rk(kM)
    if RN == "3":
        return C.invariants([irr["3"], irr["3"]], rk, sym=True), fs
    out = []; names = ("1", "1'", "1''")
    for i in range(3):
        for j in range(i, 3):
            w = C.invariants([irr[names[i]], irr[names[j]]], rk)[:, 0, 0]    # (n,d)
            for t in w:
                E = np.zeros((3, 3, fs.dim), complex); E[i, j] = t; E[j, i] = t; out.append(E)
    return (np.array(out) if out else np.zeros((0, 3, 3, fs.dim), complex)), fs


def rho_N(irr, RN):
    if RN == "3": return irr["3"]
    return (np.eye(3, dtype=complex), np.diag([1, W3, W3**2]))        # S=1 (all singlets), T=diag


def make_seesaw(kL, kN, RN="3"):
    irr = C.irreps(G); kD, kM = kN+kL, 2*kN
    if kD % 2 or kD < 0 or kM < 0: return None
    WD, fsD = _embed_D(irr, RN, kL, kD); WM, fsM = _embed_M(irr, RN, kM)
    nD, nM = len(WD), len(WM)
    m = dict(id=f"A4_L3_k{kL}_N{RN}_k{kN}", group=G, RL="3", kL=kL, RN=RN, kN=kN, kD=kD, kM=kM, n_D=nD, n_M=nM, WD=WD, WM=WM, fsD=fsD, fsM=fsM)
    if nD == 0 or nM == 0: return m

    def MD(tau, c):
        sc = np.ndim(tau) == 0
        Wc = np.einsum('m,mija->ija', np.asarray(c, complex), WD); M = np.einsum('ija,aN->Nij', Wc, fsD.eval(tau))
        return M[0] if sc else M

    def MR(tau, c):
        sc = np.ndim(tau) == 0
        Wc = np.einsum('m,mija->ija', np.asarray(c, complex), WM); M = np.einsum('ija,aN->Nij', Wc, fsM.eval(tau))
        return M[0] if sc else M

    def M_nu(tau, cD, cM):
        """tau scalar or (N,); cD (n_D,), cM (n_M,) complex -> (N,3,3) (or (3,3)) = -M_D^T M_R^{-1} M_D."""
        sc = np.ndim(tau) == 0; t = np.atleast_1d(np.asarray(tau, complex))
        D_, R_ = MD(t, cD), MR(t, cM)
        M = -np.einsum('nji,njk->nik', D_, np.linalg.solve(R_, D_))
        return M[0] if sc else M
    m.update(MD=MD, MR=MR, M_nu=M_nu)
    return m


def _gcp(fun, n):
    mod = dict(n_nu=n, M_nu=lambda ts, c: fun(ts, c))
    A, res = GB.antilinear_map(mod); V, d, inv = GB.real_basis(A)
    return dict(V=V, resid=res, dim=d, inv=inv, clean=bool(res < 1e-9 and inv < 1e-9 and d == n))


def analyse(m):
    """generic invertibility, gCP, covariance."""
    if m["n_D"] == 0 or m["n_M"] == 0:
        m.update(valid=False, M_R_invertible=False, gcp_clean=False, P_gCP=None, P_complex=None); return m
    ts = C.sample_tau(20); sv_R = []; sv_n = []
    for t in ts:
        cD = RNG.normal(size=m["n_D"])+1j*RNG.normal(size=m["n_D"]); cM = RNG.normal(size=m["n_M"])+1j*RNG.normal(size=m["n_M"])
        R = m["MR"](t, cM); s = np.linalg.svd(R, compute_uv=False); sv_R.append(s[-1]/s[0])
        s2 = np.linalg.svd(m["M_nu"](t, cD, cM), compute_uv=False); sv_n.append(s2[-1]/s2[0])
    m["M_R_invertible"] = bool(np.median(sv_R) > 1e-6); m["Mnu_rank3"] = bool(np.median(sv_n) > 1e-6)
    m["valid"] = m["M_R_invertible"] and m["Mnu_rank3"]
    gD = _gcp(m["MD"], m["n_D"]); gM = _gcp(m["MR"], m["n_M"])
    m["gcp_D"] = dict(resid=gD["resid"], dim=gD["dim"], clean=gD["clean"]); m["gcp_M"] = dict(resid=gM["resid"], dim=gM["dim"], clean=gM["clean"])
    m["gcp_clean"] = gD["clean"] and gM["clean"]
    m["real_basis_D"], m["real_basis_M"] = (gD["V"], gM["V"]) if m["gcp_clean"] else (None, None)
    m["P_gCP"] = 2+(m["n_D"]-1)+(m["n_M"]-1); m["P_complex"] = 2+2*(m["n_D"]-1)+2*(m["n_M"]-1)
    m["predictive"] = bool(m["valid"] and m["gcp_clean"] and m["P_gCP"] <= 4)
    if m["gcp_clean"]:    # direct check: real couplings => M_nu(-conj tau) = conj M_nu(tau)
        t = C.sample_tau(5); a = RNG.normal(size=m["n_D"]); b = RNG.normal(size=m["n_M"])
        m["gcp_Mnu_resid"] = float(np.abs(m["M_nu"](-t.conj(), m["real_basis_D"]@a, m["real_basis_M"]@b)-m["M_nu"](t, m["real_basis_D"]@a, m["real_basis_M"]@b).conj()).max()
                                   / np.abs(m["M_nu"](t, m["real_basis_D"]@a, m["real_basis_M"]@b)).max())
    return m


def covariance(m):
    """check (a): M_D, M_R, M_nu transformation law at S and T for random complex couplings, random tau."""
    irr = C.irreps(G); rL = irr["3"]; rN = rho_N(irr, m["RN"]); out = {}
    cD = RNG.normal(size=m["n_D"])+1j*RNG.normal(size=m["n_D"]); cM = RNG.normal(size=m["n_M"])+1j*RNG.normal(size=m["n_M"])
    ts = C.sample_tau(8)
    for name, idx, g, fac in (("T", 1, lambda t: t+1, lambda t: 1.0), ("S", 0, lambda t: -1/t, lambda t: t)):
        N_, L_ = rN[idx], rL[idx]; rr = {}
        D0, D1 = m["MD"](ts, cD), m["MD"](g(ts), cD)
        pred = np.array([fac(t)**m["kD"]*N_.conj()@d@L_.conj().T for t, d in zip(ts, D0)]); rr["MD"] = np.abs(D1-pred).max()/np.abs(D1).max()
        R0, R1 = m["MR"](ts, cM), m["MR"](g(ts), cM)
        pred = np.array([fac(t)**m["kM"]*N_.conj()@r@N_.conj().T for t, r in zip(ts, R0)]); rr["MR"] = np.abs(R1-pred).max()/max(np.abs(R1).max(), 1e-300)
        n0, n1 = m["M_nu"](ts, cD, cM), m["M_nu"](g(ts), cD, cM)
        pred = np.array([fac(t)**(2*m["kL"])*L_.conj()@x@L_.conj().T for t, x in zip(ts, n0)]); rr["Mnu"] = np.abs(n1-pred).max()/np.abs(n1).max()
        out[name] = {k: float(v) for k, v in rr.items()}
    return out


def charged_structures(kL):
    """census charged-lepton structures for A4, L~3, weight kL with all n_i = 1 (dicts from census_modular.build_models; M_e(tau,[ones(1)]*3) -> (N,3,3))."""
    return [m for m in C.build_models() if m["group"] == "A4" and m["RL"] == "3" and m["kL"] == kL and all(e[2] == 1 for e in m["e"])]


def build_seesaw_models():
    """list of dict(id, group, RL, kL, RN, kN, n_D, n_M, P_gCP, gcp_clean, MD_basis, MR_basis, M_nu(tau,cD,cM), real_basis_D, real_basis_M, ...)"""
    out = []
    for kL in (1, 2, 3):
        for kN in range(5):
            for RN in ("3", "S"):
                m = make_seesaw(kL, kN, RN)
                if m is None: continue
                m = analyse(m); m["MD_basis"] = m["WD"]; m["MR_basis"] = m["WM"]; out.append(m)
    return out


def summary_row(m, cov=None):
    return dict(id=m["id"], group=m["group"], RL=m["RL"], kL=m["kL"], RN=m["RN"], kN=m["kN"], kD=m["kD"], kM=m["kM"], n_D=m["n_D"], n_M=m["n_M"],
                P_gCP=m.get("P_gCP"), P_complex=m.get("P_complex"), gcp_clean=m.get("gcp_clean"), M_R_invertible=m.get("M_R_invertible"),
                valid=m.get("valid"), predictive=m.get("predictive"), gcp_D=m.get("gcp_D"), gcp_M=m.get("gcp_M"), gcp_Mnu_resid=m.get("gcp_Mnu_resid"),
                covariance=cov, n_charged_structures=len(charged_structures(m["kL"])))


# ------------------------------------------------------------------ validation (b): arXiv:2012.13390 D5-S2
def paper_forms(tau):
    import modular_a4 as MA
    Y1, Y2, Y3 = MA.Y_eta(np.atleast_1d(tau))
    y4_1 = Y1**2+2*Y2*Y3; y4_1p = Y3**2+2*Y1*Y2
    Y4 = np.stack([Y1**2-Y2*Y3, Y3**2-Y1*Y2, Y2**2-Y1*Y3], -1)                          # Y3^(4) eq.(16)
    Y6I = y4_1[:, None]*np.stack([Y1, Y2, Y3], -1); Y6II = y4_1p[:, None]*np.stack([Y3, Y1, Y2], -1)  # eq.(17)
    Y8I = ((Y1**3+Y2**3+Y3**3-3*Y1*Y2*Y3))[:, None]*np.stack([Y1, Y2, Y3], -1)           # eq.(18)
    Y8II = y4_1p[:, None]*np.stack([Y2**2-Y1*Y3, Y1**2-Y2*Y3, Y3**2-Y1*Y2], -1)
    return dict(Y2=np.stack([Y1, Y2, Y3], -1), Y4=Y4, Y6I=Y6I, Y6II=Y6II, Y8I=Y8I, Y8II=Y8II)


def paper_row(l, a, b=None):
    """Table 2 row for l_i: (a_3-mod(l+j+1,3) index) ; a,b: (N,3) forms (b optional second form); returns (N,3)."""
    idx = [(3-((l+j+1) % 3))-1 for j in (1, 2, 3)]
    return a[:, idx] if b is None else (a+b)[:, idx]


def run_validation(out):
    import D1_stage1_fit as D
    tau0 = -0.17648+1.12772j; be1, be2, ga1, ga2 = 69.56803, 158.37007, 3.93725e3, -1.61631e3
    paper = dict(s12=0.31005, s13=0.02237, s23=0.56302, delta=1.33116*180, r=0.02924)
    v = dict(model="arXiv:2012.13390 D5-S2", tau=[tau0.real, tau0.imag], paper=paper)
    m = analyse(make_seesaw(-1, 1, "3")); v["generator"] = dict(id=m["id"], n_D=m["n_D"], n_M=m["n_M"], kD=m["kD"], kM=m["kM"], cov=covariance(m))
    # structures vs paper Table 3
    ts = C.sample_tau(6); P1 = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], float)
    MDg = m["MD"](ts, np.ones(1)); sD = [np.vdot(P1.ravel(), x.ravel())/np.vdot(P1.ravel(), P1.ravel()) for x in MDg]
    v["MD_vs_P1_resid"] = float(max(np.abs(x-s*P1).max()/np.abs(x).max() for x, s in zip(MDg, sD)))
    F = paper_forms(ts); T = lambda Y: np.stack([np.stack([2*Y[:, 0], -Y[:, 2], -Y[:, 1]], -1), np.stack([-Y[:, 2], 2*Y[:, 1], -Y[:, 0]], -1), np.stack([-Y[:, 1], -Y[:, 0], 2*Y[:, 2]], -1)], -2)
    TN = T(F["Y2"]); MRg = m["MR"](ts, np.ones(1)); sR = [np.vdot(a.ravel(), b.ravel())/np.vdot(a.ravel(), a.ravel()) for a, b in zip(TN, MRg)]
    v["MR_vs_paperTY2_resid"] = float(max(np.abs(b-s*a).max()/np.abs(b).max() for a, b, s in zip(TN, MRg, sR)))
    # charged-lepton rows of paper (Table 2) vs generator invariant spaces (k'=4,6,8 ; l=0,1)
    irr = C.irreps(G); chk = {}
    for kk, l, RE in ((4, 0, "1"), (6, 1, "1'"), (8, 1, "1'")):
        fs, rk = _rk(kk); We = C.invariants([irr[RE], irr["3"]], rk)[:, 0]
        B = np.stack([np.einsum('ja,aN->Nj', w, fs.eval(ts)) for w in We], -1).reshape(-1, len(We))
        key = {4: [paper_row(l, F["Y4"])], 6: [paper_row(l, F["Y6I"]), paper_row(l, F["Y6II"])], 8: [paper_row(l, F["Y8I"]), paper_row(l, F["Y8II"])]}[kk]
        rs = []
        for p in key:
            x, *_ = np.linalg.lstsq(B, p.reshape(-1), rcond=None); rs.append(float(np.linalg.norm(B@x-p.reshape(-1))/np.linalg.norm(p)))
        chk[f"k{kk}_l{l}"] = dict(n_generator=len(We), proj_resid_paper_rows=rs)
    v["charged_rows_in_generator_space"] = chk
    # paper M_E (verbatim ratios) and M_nu from the generator
    def Kpaper(t):
        F = paper_forms(t)
        return np.stack([paper_row(0, F["Y4"]), be1*paper_row(1, F["Y6I"])+be2*paper_row(1, F["Y6II"]), ga1*paper_row(1, F["Y8I"])+ga2*paper_row(1, F["Y8II"])], 1)
    Kp = Kpaper(np.array([tau0]))[0]; sv = np.linalg.svd(Kp, compute_uv=False)[::-1]
    v["paper_ME_sv_ratios"] = dict(me_mmu=float(sv[0]/sv[1]), mmu_mtau=float(sv[1]/sv[2]), paper=[0.00474, 0.05857])
    rows = []
    def dev(o): return max(abs(o[k]/paper[k]-1) for k in ("s12", "s13", "s23", "r")), abs(((o["delta"]-paper["delta"]+180) % 360)-180)
    # (i) direct: paper charged-lepton couplings verbatim, U = Ue^dag Unu
    import R03c_s4_models as R3
    Mn = m["M_nu"](np.array([tau0]), np.ones(1), np.ones(1)); Mn = Mn/np.abs(Mn).max()
    mm, Unu = D.takagi_a4(Mn); ev, Ue = np.linalg.eigh(Kp.conj().T@Kp)
    U = np.einsum('ia,nij->naj', Ue.conj(), Unu)
    o = R3.observables(U, mm, np.array([0]), np.array([0])); o = {k: float(np.ravel(o[k])[0]) for k in ("s13", "s12", "s23", "r", "delta")}
    d1, d2 = dev(o); v["direct_paper_ME"] = dict(obs=o, max_rel_dev=float(d1), ddelta_deg=float(d2))
    # (ii) D1 solver (same as V01): charged weights solved to mass ratios; rows fixed ratios inside
    _SAVED = (D.ME, D.MMU, D.MTAU, D.S2T, D.S3T)
    def run(label, ratios=None):
        D.ME, D.MMU, D.MTAU, D.S2T, D.S3T = _SAVED
        if ratios is not None:
            D.ME, D.MMU, D.MTAU = ratios; _e = np.array(ratios)**2
            D.S2T = (_e[0]*_e[1]+_e[0]*_e[2]+_e[1]*_e[2])/_e.sum()**2; D.S3T = _e.prod()/_e.sum()**3
        mod = dict(M_e=lambda taus, _c: Kpaper(np.atleast_1d(taus)), M_nu=lambda taus, _c: m["M_nu"](np.atleast_1d(taus), np.ones(1), np.ones(1)))
        res, nr = D.obs_all(mod, np.array([tau0])); ob = res[0]["obs"][0]; best = None
        for b in range(ob.shape[0]):
            if not np.all(np.isfinite(ob[b])): continue
            oo = dict(zip(D.KEYS, [float(x) for x in ob[b]])); a1, a2 = dev(oo)
            if best is None or a1+a2/180 < best["max_rel_dev"]+best["ddelta_deg"]/180: best = dict(obs=oo, max_rel_dev=float(a1), ddelta_deg=float(a2), branch=b)
        v["solver_"+label] = best
    run("pole_ratios"); run("paper_ratios", (0.004737*0.05857, 0.05857, 1.0))
    D.ME, D.MMU, D.MTAU, D.S2T, D.S3T = _SAVED
    ok = lambda r: r is not None and r["max_rel_dev"] < 0.02 and r["ddelta_deg"] < 3
    v["PASS_direct"] = ok(v["direct_paper_ME"]); v["PASS_solver_paper_ratios"] = ok(v["solver_paper_ratios"]); v["PASS_solver_pole"] = ok(v["solver_pole_ratios"])
    v["PASS_structure"] = bool(v["MD_vs_P1_resid"] < 1e-8 and v["MR_vs_paperTY2_resid"] < 1e-8)
    out["validation_b"] = v


def main():
    ms = build_seesaw_models(); rows = []
    print(f"{'id':22s} kD kM nD nM P  clean Rinv valid pred | cov(max resid)")
    for m in ms:
        cov = covariance(m) if m["n_D"] and m["n_M"] else None
        cm = max(max(d.values()) for d in cov.values()) if cov else None
        rows.append(summary_row(m, cov))
        print(f"{m['id']:22s} {m['kD']:2d} {m['kM']:2d} {m['n_D']:2d} {m['n_M']:2d} {m.get('P_gCP')!s:3} {m.get('gcp_clean')!s:5} {m.get('M_R_invertible')!s:5} {m.get('valid')!s:5} {m.get('predictive')!s:5} | {cm}")
    out = dict(models=rows)
    byc = {}
    for r in rows:
        k = f"nD={r['n_D']},nM={r['n_M']},P={r['P_gCP']}"; byc[k] = byc.get(k, 0)+1
    out["counts_by_nD_nM_P"] = byc
    vm = [r for r in rows if r["valid"]]
    out["n_models"] = len(rows); out["n_valid"] = len(vm); out["n_gcp_clean_of_valid"] = sum(bool(r["gcp_clean"]) for r in vm)
    out["n_predictive"] = sum(bool(r["predictive"]) for r in rows)
    out["max_covariance_residual"] = max((max(max(d.values()) for d in r["covariance"].values()) for r in rows if r["covariance"]), default=None)
    out["not_implemented"] = ["N^c singlets with different weights per singlet", "S4", "general X != 1 CP matrices"]
    print(byc); print({k: out[k] for k in ("n_models", "n_valid", "n_gcp_clean_of_valid", "n_predictive", "max_covariance_residual")})
    run_validation(out)
    print(json.dumps(out["validation_b"], indent=1, default=float))
    os.makedirs(os.path.join(HERE, "..", "results"), exist_ok=True)
    json.dump(out, open(os.path.join(HERE, "..", "results", "census_seesaw.json"), "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
