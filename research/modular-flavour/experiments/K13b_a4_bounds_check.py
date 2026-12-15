"""K1.3b -- (1,2) do the earlier A4 weight-2 bounds apply to K13's grammar? (3) convention check of K13's CKM extraction on a published point.
FROZEN SPEC (before running; 2026-12-15).
(1) Bounds are quoted verbatim (README.md / PLAN-RESULTS.md of a4-composite-seed, line numbers recorded in the JSON) and their stated domain is recorded.
(2) Applicability test, mechanical: a bound applies to a K13 structure only if (a) all three rows are the weight-2 triplet (k_i=2, n_i=1, cyclic permutations of Y^(2)_3 => equal row norms t, |G_ij|=|z|),
    (b) rows (e^c / u^c / d^c side) carry the suppression D, and (c) D has the stated form (s,1,1) or (s,s,1) [mass-ratio bounds], or suppression acts on the LEFT (L/Q) index [|V_cb| bound].
    Numerical sanity: sigma_max^2<=1.5t, sigma_mid^2>=0.75t, |z|<=t/2 are checked for bare weight-2 K13 rows on random tau; K13's solved row weights on its 5 best pairs are
    compared with the (s,s,1)/(s,1,1) forms. Verdict is reported, not tuned. Bounds "explain the closure" only if they exclude the CKM targets for the K13 pairs; otherwise 'no'.
(3) Convention check. Model A of 2409.15823 is a 2O model with Q=2+1' (doublet+singlet) and u^c in 2^ : NOT representable in census_modular (A4/S4 only, Q triplet) -> deviation, disclosed.
    Substitute: Model B of 2012.13390 (Yao-Lu-Ding, A4, Q_L~3, rows u^c,c^c,t^c,d^c,s^c,b^c, weights 2,4,6,4,6,8 => exactly the census A4 L=3 grammar, except n=2 rows for t^c,s^c,b^c),
    unified best fit Eq.(68) (sources/quark_benchmarks.md) and predictions Eq.(69). Rows built from Table 2 of the paper (l=0: (Y1,Y3,Y2) ordering, l=1: (Y3,Y2,Y1)), forms Eqs.(16)-(18), Y_i from modular_a4.Y_eta (same basis).
    CKM with K13's convention: U_x = eigenvectors of M^dag M (L-space/right singular vectors; = D1.charged_branches H), V=U_u^dag U_d, observables via K13.ckm_obs. Also (i) feed the paper's rows and ratios through K13's
    branch solver and take the min chi2 over all branch pairs vs Eq.(69) angles. Alternatives tested only if the main convention fails: left singular vectors, conj, transpose.
    PASS: theta12,theta13,theta23 each within 2% of Eq.(69) values (0.22719,0.00350,0.03988) and delta within 5 deg of 0.38850*pi (=69.93 deg). Mass ratios reported (preflight on the matrix reconstruction; 2% not required).
    If a convention bug is found: rerun K13 grid for top 20 pairs with the corrected convention only.
No criterion changes after seeing results.
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
import K13_quark_tau as K, D1_stage1_fit as D, census_modular as C, modular_a4 as A4m

OUT = {"spec": __doc__}
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "electron-proton-seed", "a4-composite-seed", "README.md")  # path inside clickbytes/SEED
OUT["bounds_verbatim"] = {f"README.md:{n}": open(A).read().split("\n")[n-1] for n in (9, 13, 18, 20, 22, 24, 58, 85, 87)}

# ---------------------------------------------------------------- (2) applicability
S = K.structures(); J = json.load(open(os.path.join(HERE, "..", "results", "K13_quark_tau.json")))
ks = lambda m: [e[1]+m["kL"] for e in m["e"]]
allw2 = {key: [m["id"] for m in ms if ks(m) == [2, 2, 2]] for key, ms in S.items()}
OUT["structures_total"] = sum(len(v) for v in S.values())
OUT["structures_all_rows_weight2"] = {f"{k[0]}_{k[1]}_k{k[2]}": v for k, v in allw2.items() if v}
byid = {m["id"]: m for ms in S.values() for m in ms}
rng = np.random.default_rng(1); T = rng.uniform(-.5, .5, 300)+1j*rng.uniform(.9, 2.5, 300)
chk = {}
for k, ids in allw2.items():
    for i in ids:
        Kc = byid[i]["M_e"](T, [np.ones(1)]*3); G = np.einsum('nia,nja->nij', Kc, Kc.conj()); t = np.einsum('nii->ni', G).real
        sv = np.linalg.svd(Kc, compute_uv=False); tt = t.mean(1)
        z = np.abs(G[:, [0, 0, 1], [1, 2, 2]]); chk[i] = dict(rows_equal_norm=bool(np.allclose(t, t[:, :1], rtol=1e-6)), off_equal=bool(np.allclose(z, z[:, :1], rtol=1e-6)),
            smax2_le_1p5t=bool((sv[:, 0]**2 <= 1.5*tt*(1+1e-9)).all()), smid2_ge_0p75t=bool((sv[:, 1]**2 >= .75*tt*(1-1e-9)).all()), z_le_t_over_2=bool((z.max(1) <= tt/2*(1+1e-9)).all()))
OUT["bare_weight2_bound_checks"] = chk
best = []
for r in J["best"][:5]:
    mu, md = byid[r["up"]], byid[r["down"]]
    ent = dict(up=r["up"], down=r["down"], chi2=r["chi2"], tau=r["tau"], obs=r["obs"], up_weights=ks(mu), down_weights=ks(md), all_weight2_up=ks(mu) == [2, 2, 2], all_weight2_down=ks(md) == [2, 2, 2])
    tau = np.array([r["tau"][0]+1j*r["tau"][1]])
    for nm, m, rt in (("u", mu, K.RU), ("d", md, K.RD)):
        K.set_ratios(*rt); Kc = m["M_e"](tau, [np.ones(1)]*3); roots, n2 = D.solve_p(Kc)
        ws = []
        for p in roots[0]:
            w = np.sort(np.sqrt(p/n2[0])/np.sqrt(p/n2[0]).max()); ws.append(w.tolist())
        ent["row_weights_sorted_"+nm] = ws
    best.append(ent)
OUT["k13_best5"] = best
# which side: K13 couplings multiply rows (u^c,d^c); L(Q) index = columns; CKM uses right sing. vectors U (columns)
OUT["applicability_verdict"] = ("see reply; mass-ratio bounds: only the all-weight-2, D=(s,s,1)/(s,1,1) subclass; |V_cb| bound: assumes suppression on the LEFT index (README.md:85,87), K13 suppresses the e^c-row index.")

# ---------------------------------------------------------------- (3) convention check, Model B (A4, 2012.13390)
tau = -0.17492+1.13648j; Y1, Y2, Y3 = [complex(x) for x in A4m.Y_eta(np.array([tau]))[:, 0]]
f2 = np.array([Y1, Y2, Y3]); f4 = np.array([Y1**2-Y2*Y3, Y3**2-Y1*Y2, Y2**2-Y1*Y3])
f6I = (Y1**2+2*Y2*Y3)*np.array([Y1, Y2, Y3]); f6II = (Y3**2+2*Y1*Y2)*np.array([Y3, Y1, Y2])
f8I = (Y1**3+Y2**3+Y3**3-3*Y1*Y2*Y3)*np.array([Y1, Y2, Y3]); f8II = (Y3**2+2*Y1*Y2)*np.array([Y2**2-Y1*Y3, Y1**2-Y2*Y3, Y3**2-Y1*Y2])
l0 = lambda f: np.array([f[0], f[2], f[1]]); l1 = lambda f: np.array([f[2], f[1], f[0]])      # Table 2 of the paper
Mu = np.array([l0(f2), 462.725*l0(f4), 7.66928e3*l0(f6I)-1.51202e5*l0(f6II)])
Md = np.array([l0(f4), 235.8*l1(f6I)+14.197*l1(f6II), 94.9129*l1(f8I)+3.84761*l1(f8II)])
sv = lambda M: np.linalg.svd(M, compute_uv=False)[::-1]
su, sd_ = sv(Mu), sv(Md)
ratios = dict(mu_mc=su[0]/su[1], mc_mt=su[1]/su[2], md_ms=sd_[0]/sd_[1], ms_mb=sd_[1]/sd_[2])
PAPER = dict(t12=0.22719, t13=0.00350, t23=0.03988, delta_deg=0.38850*180, mu_mc=0.00166, mc_mt=0.00289, md_ms=0.04605, ms_mb=0.01837)
OUT["modelB_paper"] = PAPER; OUT["modelB_mass_ratios_built"] = ratios
def obs(Uu, Ud): return K.ckm_obs(Uu[None, None], Ud[None, None])[0, 0, 0]
def right(M): w, U = np.linalg.eigh(M.conj().T@M); return U            # K13/D1: H = K^dag K  -> L-space (right sing.) vectors, ascending
def left(M): w, U = np.linalg.eigh(M@M.conj().T); return U
convs = {"K13 (right sv of M, V=Uu^dag Ud)": (right(Mu), right(Md)), "left sv of M": (left(Mu), left(Md)),
         "conj(M), right sv": (right(Mu.conj()), right(Md.conj())), "M^T, right sv": (right(Mu.T), right(Md.T)), "M^T, left sv": (left(Mu.T), left(Md.T))}
def cmp(o):
    r = dict(t12=o[0], t13=o[1], t23=o[2], delta_deg=o[3])
    rel = [abs(o[i]/PAPER[k]-1) for i, k in enumerate(("t12", "t13", "t23"))]; dd = abs((o[3]-PAPER["delta_deg"]+180) % 360-180)
    return dict(r, rel_dev=rel, ddelta_deg=float(dd), PASS=bool(max(rel) <= 0.02 and dd <= 5))
OUT["conventions"] = {n: cmp(obs(*u)) for n, u in convs.items()}
# through K13's own branch solver: unit-coupling rows are the paper's rows (paper's relative couplings inside), ratios set to paper's predictions
def solver_check(Mu, Md):
    res = []
    Bs = []
    for M, rt in ((Mu, (PAPER["mu_mc"], PAPER["mc_mt"])), (Md, (PAPER["md_ms"], PAPER["ms_mb"]))):
        K.set_ratios(*rt); Ue, ok, nr, P = D.charged_branches(M[None]); Bs.append((Ue, ok))
    ch, ob = K.pair_eval(Bs[0], Bs[1], np.array([PAPER["t12"], PAPER["t13"], PAPER["t23"], PAPER["delta_deg"]]))
    a, b = np.unravel_index(np.argmin(ch[0]), ch[0].shape)
    return dict(n_branches=[int(Bs[0][1].sum()), int(Bs[1][1].sum())], min_chi2_vs_paper=float(ch.min()), obs=[float(x) for x in ob[0, a, b]], branches=[int(a), int(b)])
OUT["k13_branch_solver_on_paper_rows"] = solver_check(Mu, Md)
OUT["bug_found"] = not OUT["conventions"]["K13 (right sv of M, V=Uu^dag Ud)"]["PASS"]
if OUT["bug_found"]: OUT["note"] = "main convention failed; see alternatives; no K13 rerun is done unless an alternative passes and is justified"
json.dump(OUT, open(os.path.join(HERE, "..", "results", "K13b_a4_bounds_check.json"), "w"), indent=1, default=str)
print(json.dumps({k: OUT[k] for k in ("modelB_mass_ratios_built", "conventions", "k13_branch_solver_on_paper_rows", "structures_all_rows_weight2", "bug_found")}, indent=1, default=str))
for b in best: print(b["up"], b["down"], b["up_weights"], b["down_weights"], [np.round(w, 4).tolist() for w in b["row_weights_sorted_u"]][:3])
print(chk)
