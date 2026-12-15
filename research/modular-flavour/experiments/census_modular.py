"""census_modular.py -- GENERIC numerical generator of modular-invariant lepton mass-matrix models (A4, S4).
No Clebsch-Gordan tables: all invariant tensors are null-spaces of (rho(g)^T - 1) on tensor-product spaces.
Run:  .venv/bin/python experiments/census_modular.py   -> test report on stdout, results/census_generator.json

CONVENTIONS (stated explicitly)
 * Modular forms of weight k: Y_k(gamma tau) = (c tau + d)^{k} rho_k(gamma) Y_k(tau); concretely (as in modular_a4 / modular_s4)
     Y_k(tau+1) = rho_k(T) Y_k(tau),   Y_k(-1/tau) = tau^k rho_k(S) Y_k(tau).
 * Matter fields (chiral superfields) transform psi(gamma tau) = (c tau + d)^{-k_psi} rho_psi(gamma) psi  (weight -k_psi in the sense of
   Feruglio 1706.08749 / Penedo-Petcov 1806.11040). A term  W_{abc..} psi1_a psi2_b ... Y_{k,c} is invariant iff the total weight
   sum k_psi = k and  R^T W = W  for g = S,T with R = rho_psi1 (x) rho_psi2 (x) ... (x) rho_k  (W contracts with the fields, hence R^T).
   The overall weight sum must be even (then the -1 of SL(2,Z) acts trivially on every term; for odd k_psi the single field picks a sign
   under S^2 = -1, which is harmless for the Lagrangian; rho_psi(S)^2 = 1 is used for all fields, as in both papers).
 * Neutrino:  W_nu = (1/Lambda) Hu^2 (L L Y_{2 kL})_1 ,  M_nu_ij = sum_m c_m sum_a W^m_{ij a} Y_a(tau),  W symmetric in (i,j).
 * Charged leptons: W_e = Hd sum_i E^c_i L_j  W^{i}_{j a} Y^{(k_i)}_a, k_i = kE_i + kL (even, in {2,4,6}), invariants of rho_Ei (x) rho_L (x) rho_k.
     M_e[i,j] = sum_m c_{i,m} sum_a W^{i,m}_{j a} Y_a  (rows = E^c_i, columns = L_j; same orientation as Feruglio's Ye and Penedo's lambda).
 * Irreps (labels are MINE): A4: 1 (T=1), 1' (T=w), 1'' (T=w^2), 3 (rhoS,rhoT of modular_a4); all with S^2=(ST)^3=T^3=1.
     S4 (Gamma_4): 1 (S=1,T=1), 1' (S=-1,T=-1), 2 (rho2), 3 (rho3), 3' (rho3p=-rho3), all from modular_s4.py (A.4-A.6 of 1806.11040);
     S^2=(ST)^3=T^4=1.  modular_s4 provides ALL of 2,3,3' (the weight-2 forms are 2 + 3'); 1,1' I add (trivially).
 * Basis of M_k: an independent subset of degree-k/2 monomials of the weight-2 forms (pivoted QR on SVD rank), kept in natural index order;
   hence for k=2 the basis is exactly (Y1..Yn) of the verified modules.
 * 'real couplings' (P_net, generalized CP) is only a COUNT here: the invariant tensors W are given in an RREF basis, which is not
   claimed to be a gCP-adapted basis. The callables accept complex couplings.

LITERATURE DEFINITIONS (fetched from arXiv PDFs and read with pdftotext in this session; copied, not from memory)
 Feruglio 1706.08749, Sec.3.1.2 "Example 1: neutrino masses from the Weinberg operator": A4, L ~ 3, kL = +1, ku = 0 'uniquely determine
   the form of the Weinberg operator: w_nu = (1/Lambda)(Hu Hu L L Y)_1 (37)'; charged leptons via flavon phi_T=(u,0,0), me = diag(alpha,beta,gamma) u vd (36)
   (NOT in the class generated here: flavon). m_nu = [[2Y1,-Y3,-Y2],[-Y3,2Y2,-Y1],[-Y2,-Y1,2Y3]] vu^2 u/Lambda (38); 'the fourth parameter Lambda
   controls the absolute scale' => n_nu = 1.
 Penedo-Petcov 1806.11040: W = alpha E^c L Hd f_E(Y) + (g/Lambda) L Hu L Hu f_W(Y).
   Model I (kL=1), Table 2: rho_L ~ 3 : E1c,E2c,E3c ~ 1',1,1' with k = 1,3,3  (L ~ 3': 1,1',1) ;  W^I (30) = alpha E1c (L Y3')_1 Hd + beta E2c (L Y3'^2)_1 Hd
   + gamma E3c (L Y2 Y3')_1 Hd + (g1/Lambda)(L^2 Y2)_1 Hu^2 ;  M_nu^I (31) = (2 g1 vu^2/Lambda) [[0,Y2,Y1],[Y2,Y1,0],[Y1,0,Y2]]  => n_nu = 1;
   M_e^I (32) = vd [alpha(Y3,Y5,Y4); beta(Y1Y4-Y2Y5, Y1Y3-Y2Y4, Y1Y5-Y2Y3); gamma(Y1Y4+Y2Y5, Y1Y3+Y2Y4, Y1Y5+Y2Y3)]^dagger.
   Model II (kL=2), Table 4: E^c ~ 1',1,1' (L~3) with k = 0,2,2; W^II (34)/(35): three independent singlets g, g', g''  => n_nu = 3:
   M_nu^II (36) = (2 g' vu^2/Lambda){[[ (g/g')Y1Y2, Y2^2, Y1^2],[Y2^2, Y1^2,(g/g')Y1Y2],[Y1^2,(g/g')Y1Y2,Y2^2]]
      + (1/2)(g''/g')[[2(Y1Y4-Y2Y5), -(Y1Y3-Y2Y4), -(Y1Y5-Y2Y3)],[.., 2(Y1Y5-Y2Y3), -(Y1Y4-Y2Y5)],[.., .., 2(Y1Y3-Y2Y4)]]}.
   The paper states (Sec.3.2) kL=1: k_i odd, k_i=1 needs rho_i ~ 1' for L~3; 'if two singlets share the same weight and representation
   the rank of the charged lepton mass matrix is lower' -> implemented here as a generic-rank-3 validity test.
"""
import sys, os, json, time, itertools
import numpy as np
import scipy.linalg as sla

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import modular_a4 as A4m
import modular_s4 as S4m

W3 = np.exp(2j*np.pi/3)
RNG = np.random.default_rng(20260401)
TOL_NULL = 1e-8
REPORT = []          # (name, passed, text)


def check(name, ok, text=""):
    REPORT.append((name, bool(ok), text))
    print(f"  [{'PASS' if ok else 'FAIL'}] {name} {text}")


def sample_tau(n, rng=RNG):
    # wide region (Im down to 0.4) decorrelates the monomials: conditioning of rho_6(S4) improves from 1e-8 to ~1e-12
    return rng.uniform(-.7, .7, n) + 1j*rng.uniform(0.4, 1.2, n)


# ------------------------------------------------------------------ groups
GROUPS = {
    "A4": dict(Y=lambda t: A4m.Y_eta(t), nf=3, N=3, expected=lambda k: k+1),
    "S4": dict(Y=lambda t: S4m.Y_forms(t), nf=5, N=4, expected=lambda k: 2*k+1),
}


class FormSpace:
    """Space M_k of weight-k forms, k even, spanned by degree-k/2 monomials of the weight-2 forms."""
    def __init__(self, G, k, ntau=200):
        self.G, self.k = G, k
        g = GROUPS[G]
        self.Yf = g["Y"]
        deg = k//2
        monos = list(itertools.combinations_with_replacement(range(g["nf"]), deg))
        self.all_monos = monos
        A = self._mono_eval(monos, self.Yf(sample_tau(ntau)))
        An = A/np.linalg.norm(A, axis=1, keepdims=True)
        sv = np.linalg.svd(An, compute_uv=False)
        r = int(np.sum(sv > 1e-9*sv[0]))
        self.sv_gap = (sv[r-1]/sv[0], (sv[r]/sv[0]) if r < len(sv) else 0.0)
        _, _, piv = sla.qr(An.T, pivoting=True, mode='economic')
        sel = sorted(piv[:r])
        self.monos = [monos[i] for i in sel]
        self.dim = r
        self.expected = g["expected"](k)
        self._rho()

    @staticmethod
    def _mono_eval(monos, Y):
        return np.stack([np.prod(Y[list(m)], axis=0) for m in monos])

    def eval(self, tau):
        tau = np.atleast_1d(np.asarray(tau, dtype=complex))
        return self._mono_eval(self.monos, self.Yf(tau))          # (dim, N)

    def _rho(self):
        P = sample_tau(300)
        B0 = self.eval(P); wgt = 1/np.linalg.norm(B0, axis=0)
        BT = self.eval(P+1)
        BS = self.eval(-1/P)/P**self.k
        self.rhoT = sla.lstsq((B0*wgt).T, (BT*wgt).T)[0].T
        self.rhoS = sla.lstsq((B0*wgt).T, (BS*wgt).T)[0].T
        Pt = sample_tau(100)                                    # held-out residuals
        B0 = self.eval(Pt)
        self.resT = np.abs(self.rhoT@B0 - self.eval(Pt+1)).max()/np.abs(B0).max()
        self.resS = np.abs(self.rhoS@B0 - self.eval(-1/Pt)/Pt**self.k).max()/np.abs(B0).max()
        I = np.eye(self.dim); N = GROUPS[self.G]["N"]
        ST = self.rhoS@self.rhoT
        mp = np.linalg.matrix_power
        self.rel = dict(S2=np.abs(mp(self.rhoS, 2)-I).max(), ST3=np.abs(mp(ST, 3)-I).max(),
                        TN=np.abs(mp(self.rhoT, N)-I).max())


_FS = {}
def space(G, k):
    if (G, k) not in _FS:
        _FS[(G, k)] = FormSpace(G, k)
    return _FS[(G, k)]


# ------------------------------------------------------------------ irreps
def irreps(G):
    one = np.ones((1, 1), complex)
    if G == "A4":
        return {"1": (one, one), "1'": (one, W3*one), "1''": (one, W3**2*one),
                "3": (A4m.rhoS().astype(complex), A4m.rhoT())}
    S2, T2 = S4m.rho2(); S3, T3 = S4m.rho3(); S3p, T3p = S4m.rho3p()
    return {"1": (one, one), "1'": (-one, -one), "2": (S2.astype(complex), T2.astype(complex)),
            "3": (S3, T3), "3'": (S3p, T3p)}


def irrep_checks(G):
    N = GROUPS[G]["N"]; mp = np.linalg.matrix_power; out = {}
    for n, (S, T) in irreps(G).items():
        I = np.eye(len(S))
        r = dict(S2=np.abs(mp(S, 2)-I).max(), ST3=np.abs(mp(S@T, 3)-I).max(), TN=np.abs(mp(T, N)-I).max(),
                 unitS=np.abs(S@S.conj().T-I).max(), unitT=np.abs(T@T.conj().T-I).max())
        out[n] = r
    return out


def rref(M, tol=1e-9):
    M = M.copy(); r = 0
    for c in range(M.shape[1]):
        if r >= M.shape[0]: break
        p = r+np.argmax(np.abs(M[r:, c]))
        if abs(M[p, c]) < tol: continue
        M[[r, p]] = M[[p, r]]; M[r] /= M[r, c]
        for i in range(M.shape[0]):
            if i != r: M[i] -= M[i, c]*M[r]
        r += 1
    M[np.abs(M) < tol] = 0
    return M[:r]


NULL_GAPS = []
def invariants(fields, rk, sym=False, transpose=True):
    """fields: list of (S,T) of matter irreps; rk=(S,T) of the form space. Returns (n, d1,..,dn, dk) basis of invariant tensors
    (R^T W = W, i.e. W contracts with fields).  sym: symmetric under swapping the first two indices (two equal 3-dim fields)."""
    dims = [len(f[0]) for f in fields]+[len(rk[0])]
    def R(idx):
        out = np.eye(1)
        for f in fields+[rk]:
            out = np.kron(out, f[idx])
        return out
    rows = []
    for idx in (0, 1):
        Rg = R(idx); Rg = Rg.T if transpose else Rg
        rows.append(Rg-np.eye(len(Rg)))
    if sym:
        d0, d1 = dims[0], dims[1]; rest = int(np.prod(dims[2:]))
        P = np.zeros((d0*d1*rest, d0*d1*rest))
        for i in range(d0):
            for j in range(d1):
                for r_ in range(rest):
                    P[(i*d1+j)*rest+r_, (j*d0+i)*rest+r_] = 1
        rows.append(P-np.eye(len(P)))
    Mx = np.vstack(rows)
    _, s, Vh = np.linalg.svd(Mx)
    nz = int(np.sum(s < TOL_NULL))
    big = s[s >= TOL_NULL]
    NULL_GAPS.append((big.min() if len(big) else np.inf, s[s < TOL_NULL].max() if nz else 0.0))
    null = Vh[len(s)-nz:].conj() if nz else np.zeros((0, Mx.shape[1]))
    null = rref(null) if nz else null
    return null.reshape((len(null),)+tuple(dims))


# ------------------------------------------------------------------ models
TAU0 = np.array([0.1+1.1j, -0.3+0.95j, 0.25+1.4j, -0.05+0.8j, 0.4+1.2j])


def rowfun(Wt, fs):
    """Wt (n,3,d) -> signature (n, len(TAU0)*3) of the functions f_j(tau)=sum_a W_ja Y_a(tau)."""
    B = fs.eval(TAU0)
    return np.einsum('mja,ap->mpj', Wt, B).reshape(len(Wt), -1)


def same_space(A, B, tol=1e-7):
    if len(A) != len(B): return False
    def nr(X): return X/np.linalg.norm(X, axis=1, keepdims=True)
    A, B = nr(A), nr(B)
    r = lambda X: np.linalg.matrix_rank(X, tol=tol)
    return r(A) == r(B) == r(np.vstack([A, B]))


def build_census():
    models = []; stats = dict(options_total=0, nu_zero=0, models_rank_deficient=0, models_before_dedupe=0)
    for G in ("A4", "S4"):
        irr = irreps(G)
        three = [n for n, (S, T) in irr.items() if len(S) == 3]
        singlets = [n for n, (S, T) in irr.items() if len(S) == 1]
        for RL in three:
            for kL in (1, 2, 3):
                fsn = space(G, 2*kL)
                Wn = invariants([irr[RL], irr[RL]], (fsn.rhoS, fsn.rhoT), sym=True)
                n_nu = len(Wn)
                if n_nu == 0:
                    stats["nu_zero"] += 1; continue
                opts = []
                for RE in singlets:
                    for kE in range(0, 5):
                        k = kE+kL
                        if k % 2 or k < 2 or k > 6: continue
                        fs = space(G, k)
                        We = invariants([irr[RE], irr[RL]], (fs.rhoS, fs.rhoT))[:, 0]   # (n,3,d)
                        stats["options_total"] += 1
                        if len(We) == 0: continue
                        opts.append(dict(RE=RE, kE=kE, k=k, n=len(We), W=We, sig=rowfun(We, fs)))
                # classes of identical row function spaces
                classes = []
                for o in opts:
                    for c in classes:
                        if same_space(c["sig"], o["sig"]):
                            c["variants"].append((o["RE"], o["kE"])); break
                    else:
                        classes.append(dict(o, variants=[(o["RE"], o["kE"])]))
                for combo in itertools.combinations_with_replacement(range(len(classes)), 3):
                    stats["models_before_dedupe"] += 1
                    cs = [classes[i] for i in combo]
                    # generic rank 3 test (random couplings, random tau)
                    ok = True
                    for _ in range(2):
                        tau = sample_tau(1)
                        rows = []
                        for c in cs:
                            cc = RNG.normal(size=c["n"])+1j*RNG.normal(size=c["n"])
                            rows.append(np.einsum('m,mja,a->j', cc, c["W"], space(G, c["k"]).eval(tau)[:, 0]))
                        sv = np.linalg.svd(np.array(rows), compute_uv=False)
                        ok &= sv[-1] > 1e-6*sv[0]
                    if not ok:
                        stats["models_rank_deficient"] += 1; continue
                    ns = [c["n"] for c in cs]
                    models.append(dict(group=G, RL=RL, kL=kL, n_nu=n_nu, Wnu=Wn, k_nu=2*kL,
                                       e=[dict(RE=c["RE"], kE=c["kE"], k=c["k"], n=c["n"], W=c["W"], variants=c["variants"]) for c in cs],
                                       P_net=2+(n_nu-1)+sum(n-1 for n in ns),
                                       P_net_complex=2+2*(n_nu-1)+2*sum(n-1 for n in ns),
                                       P_gcp_gross=2+(n_nu-1)+sum(ns)))
    return models, stats


# ------------------------------------------------------------------ callables
def _make_callables(m):
    G = m["group"]; fsn = space(G, m["k_nu"]); Wn = m["Wnu"]
    fse = [space(G, e["k"]) for e in m["e"]]

    def M_nu(tau, c):
        """tau scalar or (N,) -> (3,3) or (N,3,3); c: (n_nu,) couplings (complex allowed)."""
        sc = np.ndim(tau) == 0
        Wc = np.einsum('m,mija->ija', np.asarray(c, dtype=complex), Wn)
        M = np.einsum('ija,aN->Nij', Wc, fsn.eval(tau))
        return M[0] if sc else M

    def M_e(tau, couplings):
        """couplings: sequence of 3 arrays (n_i,) ; returns (N,3,3) rows=E^c_i, cols=L_j."""
        sc = np.ndim(tau) == 0
        rows = []
        for e, fs, c in zip(m["e"], fse, couplings):
            Wc = np.einsum('m,mja->ja', np.asarray(c, dtype=complex), e["W"])
            rows.append(np.einsum('ja,aN->Nj', Wc, fs.eval(tau)))
        M = np.stack(rows, axis=1)
        return M[0] if sc else M
    return M_nu, M_e


def model_id(m):
    return f"{m['group']}_L{m['RL']}_k{m['kL']}_E[" + ",".join(f"{e['RE']}:{e['kE']}" for e in m['e']) + "]"


_CACHE = {}
def build_models():
    """List of dict(id, group, RL, kL, n_nu, e=[(RE,kE,n)], P_net, P_net_complex, M_nu(tau,c), M_e(tau,couplings))."""
    if "m" not in _CACHE:
        ms, st = build_census(); _CACHE["m"] = (ms, st)
    ms, _ = _CACHE["m"]
    out = []
    for m in ms:
        Mn, Me = _make_callables(m)
        out.append(dict(id=model_id(m), group=m["group"], RL=m["RL"], kL=m["kL"], n_nu=m["n_nu"],
                        e=[(e["RE"], e["kE"], e["n"]) for e in m["e"]], P_net=m["P_net"],
                        P_net_complex=m["P_net_complex"], M_nu=Mn, M_e=Me, _raw=m))
    return out


# ------------------------------------------------------------------ validation helpers
def sv_and_U(M):
    U, s, _ = np.linalg.svd(M)
    return s/s[0], np.abs(U)


def compare_mats(Mg, Mr):
    """Mg, Mr (N,3,3). global complex constant fit; residuals of: matrix, singular-value ratios, |U|."""
    a = Mg.reshape(-1); b = Mr.reshape(-1)
    s = np.vdot(b, a)/np.vdot(b, b)
    rm = np.abs(a-s*b).max()/np.abs(a).max()
    rs = ru = 0.0
    for X, Y in zip(Mg, Mr):
        sx, ux = sv_and_U(X); sy, uy = sv_and_U(Y)
        rs = max(rs, np.abs(sx-sy).max())
        if np.diff(sy).max() < -1e-3 and np.abs(np.diff(sy)).min() > 1e-3:   # |U| only meaningful for non-degenerate sv
            ru = max(ru, np.abs(ux-uy).max())
    return rm, rs, ru, s


def span_residual(basis, target, taus_n=None):
    """basis: (n,N,3,3) function matrices; target (N,3,3): fit with constant coefficients; relative residual."""
    A = basis.reshape(len(basis), -1).T; b = target.reshape(-1)
    x = sla.lstsq(A, b)[0]
    return np.linalg.norm(A@x-b)/np.linalg.norm(b), x


def main():
    t0 = time.time()
    out = dict()
    print("=== (1)+(2) weight-k form spaces: dimensions, rho_k(S,T) residuals, group relations ===")
    dimrows = []
    for G in ("A4", "S4"):
        for k in (2, 4, 6):
            fs = space(G, k)
            dimrows.append(dict(group=G, k=k, n_monomials=len(fs.all_monos), measured=fs.dim, expected=fs.expected,
                                sv_gap=[float(x) for x in fs.sv_gap], resT=float(fs.resT), resS=float(fs.resS),
                                S2=float(fs.rel["S2"]), ST3=float(fs.rel["ST3"]), TN=float(fs.rel["TN"])))
            check(f"{G} k={k} dim measured={fs.dim} expected={fs.expected}", fs.dim == fs.expected,
                  f"(monomials {len(fs.all_monos)}; sv/sv0 at rank edge {fs.sv_gap[0]:.1e} | {fs.sv_gap[1]:.1e})")
            check(f"{G} k={k} rho_k covariance residuals", max(fs.resT, fs.resS) < 1e-9, f"T {fs.resT:.1e} S {fs.resS:.1e}")
            check(f"{G} k={k} relations S^2,(ST)^3,T^{GROUPS[G]['N']}", max(fs.rel.values()) < 1e-8,
                  f"{fs.rel['S2']:.1e} {fs.rel['ST3']:.1e} {fs.rel['TN']:.1e} (center sign +1 for even k)")
    out["dimensions"] = dimrows
    # rho_2 vs verified modules
    f2 = space("A4", 2)
    check("A4 k=2 rho_2 == (rhoS,rhoT) of modular_a4", max(np.abs(f2.rhoS-A4m.rhoS()).max(), np.abs(f2.rhoT-A4m.rhoT()).max()) < 1e-9)
    f2 = space("S4", 2); S2_, T2_ = S4m.rho2(); S3p_, T3p_ = S4m.rho3p()
    Sb = sla.block_diag(S2_, S3p_); Tb = sla.block_diag(T2_, T3p_)
    check("S4 k=2 rho_2 == blockdiag(2, 3') of modular_s4", max(np.abs(f2.rhoS-Sb).max(), np.abs(f2.rhoT-Tb).max()) < 1e-9)

    print("=== (3) irreps ===")
    out["irreps"] = {}
    for G in ("A4", "S4"):
        ch = irrep_checks(G); out["irreps"][G] = {n: {k: float(v) for k, v in r.items()} for n, r in ch.items()}
        for n, r in ch.items():
            check(f"{G} irrep {n} (dim {len(irreps(G)[n][0])}) S^2,(ST)^3,T^{GROUPS[G]['N']}=1, unitary",
                  max(r.values()) < 1e-12, f"max dev {max(r.values()):.1e}")

    print("=== (4)-(5) census ===")
    models, stats = build_census(); _CACHE["m"] = (models, stats)
    print(f"  stats: {stats}; null-space gap (min nonzero sv / max null sv): "
          f"{min(g[0] for g in NULL_GAPS):.2e} / {max(g[1] for g in NULL_GAPS):.2e}")
    check("null-space separation (min nonzero sv >> tolerance)", min(g[0] for g in NULL_GAPS) > 1e-4 and max(g[1] for g in NULL_GAPS) < 1e-10)
    byG = {}
    for m in models: byG.setdefault(m["group"], []).append(m)
    print("  neutrino sectors (group, R_L, kL, n_nu):")
    seen = set(); nu_table = []
    for m in models:
        key = (m["group"], m["RL"], m["kL"])
        if key not in seen:
            seen.add(key); nu_table.append(dict(group=m["group"], RL=m["RL"], kL=m["kL"], n_nu=m["n_nu"]))
            print(f"    {key} n_nu={m['n_nu']}")
    out["neutrino_sectors"] = nu_table
    nu_zero = stats["nu_zero"]
    print(f"  (group,R_L,kL) sectors with n_nu=0 (no Weinberg operator): {nu_zero}")
    counts = {}
    for G, ms in byG.items():
        c = {}
        for m in ms: c[m["P_net"]] = c.get(m["P_net"], 0)+1
        counts[G] = dict(total=len(ms), by_P_net={str(k): v for k, v in sorted(c.items())})
        print(f"  {G}: {len(ms)} models (after e^c-class dedupe + rank-3 filter); by P_net {dict(sorted(c.items()))}")
    out["counts"] = counts; out["stats"] = stats
    low = [m for m in models if m["P_net"] <= 4]
    print(f"  models with P_net<=4: {len(low)}")
    hdr = f"{'id':58s} n_nu  n_i       P_net P_cplx"
    print("  "+hdr)
    for m in sorted(low, key=lambda m: (m["P_net"], m["group"], m["RL"], m["kL"])):
        print(f"  {model_id(m):58s} {m['n_nu']:^4d}  {[e['n'] for e in m['e']]!s:9s} {m['P_net']:^5d} {m['P_net_complex']:^6d}")
    out["models_P_le_4"] = [dict(id=model_id(m), group=m["group"], RL=m["RL"], kL=m["kL"], n_nu=m["n_nu"],
                                e=[dict(RE=e["RE"], kE=e["kE"], k=e["k"], n=e["n"], variants=e["variants"]) for e in m["e"]],
                                P_net=m["P_net"], P_net_complex=m["P_net_complex"], P_gcp_gross=m["P_gcp_gross"]) for m in low]
    out["all_models_summary"] = [dict(id=model_id(m), P_net=m["P_net"], n_nu=m["n_nu"]) for m in models]

    print("=== (6)+(7) validation vs literature / verified modules ===")
    bm = {(m["group"], m["RL"], m["kL"]): m for m in models}
    val = {}
    # --- Feruglio Example 1
    mF = bm.get(("A4", "3", 1))
    check("Feruglio Ex.1 class present (A4, L~3, kL=1)", mF is not None)
    check("Feruglio Ex.1 n_nu = 1 (paper: only Lambda = overall scale)", mF is not None and mF["n_nu"] == 1, f"computed n_nu={mF['n_nu'] if mF else None}")
    import a4_lepton_model as A4L
    Mn, Me = _make_callables(mF)
    Mn_F = Mn
    taus = np.concatenate([[0.0111+0.9946j, 0.008+0.98j, 1j], sample_tau(60)])
    Mg = Mn(taus, [1.0]); Mr = A4L.M_nu_weinberg(taus)
    rm, rs, ru, s = compare_mats(Mg, Mr)
    print(f"    Feruglio Ex.1: M_gen = s * M_ref, s={s:.4f}; resid matrix {rm:.2e}, sv-ratios {rs:.2e}, |U| {ru:.2e}")
    check("Feruglio Ex.1 M_nu == a4_lepton_model.M_nu_weinberg up to constant", rm < 1e-9 and rs < 1e-9 and ru < 1e-6,
          f"(matrix {rm:.1e}, sv {rs:.1e}, |U| {ru:.1e})")
    val["feruglio_ex1"] = dict(n_nu=mF["n_nu"], resid_matrix=float(rm), resid_sv=float(rs), resid_absU=float(ru), const=[s.real, s.imag])
    # --- Penedo Model I / II
    import R03c_s4_models as R3
    Pm = {}
    for RL in ("3", "3'"):
        m = bm.get(("S4", RL, 1)); Pm[RL] = m
        check(f"Penedo Model I class present (S4, L~{RL}, kL=1), n_nu=1", m is not None and m["n_nu"] == 1,
              f"computed n_nu={m['n_nu'] if m else None}")
    mI = Pm["3"]
    Mn, Me = _make_callables(mI)
    Y = S4m.Y_forms(taus)
    Mg = Mn(taus, [1.0]); Mr = R3.Mnu_I(Y)
    rm, rs, ru, s = compare_mats(Mg, Mr)
    print(f"    Penedo Model I: M_gen = s * Mnu_I, s={s:.4f}; resid matrix {rm:.2e}, sv-ratios {rs:.2e}, |U| {ru:.2e}")
    check("Penedo Model I M_nu == R03c.Mnu_I up to constant (AS PRINTED)", rm < 1e-9 and rs < 1e-9 and ru < 1e-6, f"(matrix {rm:.1e}, sv {rs:.1e}, |U| {ru:.1e})")
    val["penedo_I_as_printed"] = dict(n_nu=mI["n_nu"], resid_matrix=float(rm), resid_sv=float(rs), resid_absU=float(ru))
    Ysw = Y[[1, 0, 2, 3, 4]]                        # swap Y1<->Y2 in the paper's printed (31)
    rm2, rs2, ru2, s2 = compare_mats(Mg, R3.Mnu_I(Ysw))
    print(f"    Penedo Model I vs Mnu_I with Y1<->Y2 swapped: s={s2:.4f}; resid matrix {rm2:.2e}, sv {rs2:.2e}, |U| {ru2:.2e}")
    check("Penedo Model I M_nu == R03c.Mnu_I with Y1<->Y2 swapped, up to constant", rm2 < 1e-9 and rs2 < 1e-9 and ru2 < 1e-6, f"(matrix {rm2:.1e}, sv {rs2:.1e}, |U| {ru2:.1e})")
    val["penedo_I_Y1Y2_swapped"] = dict(resid_matrix=float(rm2), resid_sv=float(rs2), resid_absU=float(ru2))
    # DIRECT covariance test (independent of the tensor machinery): M(g tau) = (c tau+d)^{2kL} rho^{-T} M(tau) rho^{-1}
    def cov_res(Mfun, rhoS, rhoT, kL):
        t = sample_tau(20); iS = np.linalg.inv(rhoS); iT = np.linalg.inv(rhoT)
        M0 = Mfun(t); rT = Mfun(t+1)-iT.T@M0@iT; rS = Mfun(-1/t)-(t**(2*kL))[:, None, None]*(iS.T@M0@iS)
        return max(np.abs(rT).max(), np.abs(rS).max()/np.abs(t**(2*kL)).max())/np.abs(M0).max()
    S3_, T3_ = S4m.rho3()
    cr = dict(gen=cov_res(lambda t: Mn(t, [1.0]), S3_, T3_, 1),
              paper_as_printed=cov_res(lambda t: R3.Mnu_I(S4m.Y_forms(t)), S3_, T3_, 1),
              paper_swapped=cov_res(lambda t: R3.Mnu_I(S4m.Y_forms(t)[[1, 0, 2, 3, 4]]), S3_, T3_, 1))
    cF = cov_res(lambda t: A4L.M_nu_weinberg(t), A4m.rhoS().astype(complex), A4m.rhoT(), 1)
    print(f"    direct covariance residual with rho_L=3 (verified modules' matrices): generated {cr['gen']:.1e}; "
          f"R03c.Mnu_I as printed {cr['paper_as_printed']:.1e}; R03c.Mnu_I Y1<->Y2 {cr['paper_swapped']:.1e}; Feruglio M_nu_weinberg (A4) {cF:.1e}")
    check("generated Penedo-I M_nu covariant under verified rho3,rho2 data", cr['gen'] < 1e-9, f"({cr['gen']:.1e})")
    check("R03c.Mnu_I (as printed in paper (31)) covariant under verified rho3 with forms Y(tau)", cr['paper_as_printed'] < 1e-9,
          f"({cr['paper_as_printed']:.1e}) -- FAIL here means the printed matrix has Y1<->Y2 relative to the paper's own rho_2/rho_3")
    check("Feruglio M_nu_weinberg covariant", cF < 1e-9, f"({cF:.1e})")
    val["direct_covariance"] = dict(**{k: float(v) for k, v in cr.items()}, feruglio=float(cF))
    val["penedo_I"] = val["penedo_I_as_printed"]
    # L ~ 3' (paper says same results)
    m3p = Pm["3'"]; Mn3p, _ = _make_callables(m3p)
    rm3, rs3, ru3, _ = compare_mats(Mn3p(taus, [1.0]), Mr)
    print(f"    (S4, L~3', kL=1) vs Mnu_I (paper: same results): matrix resid {rm3:.2e}, sv {rs3:.2e}, |U| {ru3:.2e}")
    val["penedo_I_Lprime"] = dict(resid_matrix=float(rm3), resid_sv=float(rs3), resid_absU=float(ru3))
    # Model II
    mII = bm.get(("S4", "3", 2))
    check("Penedo Model II n_nu = 3 (g,g',g'')", mII is not None and mII["n_nu"] == 3, f"computed n_nu={mII['n_nu'] if mII else None}")
    MnII, _ = _make_callables(mII)
    basis = np.stack([MnII(taus, np.eye(mII["n_nu"])[i]) for i in range(mII["n_nu"])])
    one = np.ones(len(taus), complex); zero = np.zeros(len(taus), complex)
    M00 = R3.Mnu_II(Y, zero, zero); A1 = R3.Mnu_II(Y, one, zero)-M00; Bm = 2*(R3.Mnu_II(Y, zero, one)-M00)
    paper = [M00, A1, Bm]
    rks = np.linalg.matrix_rank(np.stack([p.reshape(-1) for p in paper]), tol=1e-9*np.abs(Bm).max())
    rr = [span_residual(basis, p)[0] for p in paper]
    print(f"    Penedo Model II: paper's 3 matrices have rank {rks}; residual of each inside generated n_nu-space: {[f'{x:.1e}' for x in rr]}")
    check("Penedo Model II: paper's 3 structures span the generated space", rks == 3 and max(rr) < 1e-8, f"(max resid {max(rr):.1e})")
    rev = [span_residual(np.stack(paper), basis[i])[0] for i in range(3)]
    check("Penedo Model II: generated basis inside paper's span (reverse)", max(rev) < 1e-8, f"(max resid {max(rev):.1e})")
    val["penedo_II"] = dict(n_nu=mII["n_nu"], paper_rank=int(rks), resid_paper_in_gen=[float(x) for x in rr], resid_gen_in_paper=[float(x) for x in rev])
    # charged leptons of Model I/II: do paper rows lie in generated row spaces?
    Yt = Y
    prow = {"alpha(Y3,Y5,Y4)": np.stack([Yt[2], Yt[4], Yt[3]], -1),
            "beta (Y1Y4-Y2Y5,Y1Y3-Y2Y4,Y1Y5-Y2Y3)": np.stack([Yt[0]*Yt[3]-Yt[1]*Yt[4], Yt[0]*Yt[2]-Yt[1]*Yt[3], Yt[0]*Yt[4]-Yt[1]*Yt[2]], -1),
            "gamma(Y1Y4+Y2Y5,Y1Y3+Y2Y4,Y1Y5+Y2Y3)": np.stack([Yt[0]*Yt[3]+Yt[1]*Yt[4], Yt[0]*Yt[2]+Yt[1]*Yt[3], Yt[0]*Yt[4]+Yt[1]*Yt[2]], -1)}
    evalrow = {}
    val["penedo_Me_rows"] = {}
    for kL_, pm in ((1, mI), (2, mII)):
        # options for this sector: re-derive per option (RE,kE)
        irr = irreps("S4"); opts = {}
        for RE in ("1", "1'"):
            for kE in range(0, 5):
                k = kE+kL_
                if k % 2 or k < 2 or k > 6: continue
                fs = space("S4", k); We = invariants([irr[RE], irr["3"]], (fs.rhoS, fs.rhoT))[:, 0]
                if len(We): opts[(RE, kE)] = (We, fs)
        for pname, pr in prow.items():
            hit = []
            for (RE, kE), (We, fs) in opts.items():
                funcs = np.einsum('mja,aN->mNj', We, fs.eval(taus))
                A = funcs.reshape(len(We), -1).T; b = pr.reshape(-1)
                x = sla.lstsq(A, b)[0]; res = np.linalg.norm(A@x-b)/np.linalg.norm(b)
                if res < 1e-8: hit.append(f"({RE},kE={kE})")
            print(f"    Model {'I' if kL_==1 else 'II'} (kL={kL_}) paper row {pname} lies in generated row space of: {hit if hit else 'NONE'}")
            val["penedo_Me_rows"][f"kL{kL_}:{pname}"] = hit
    # expected paper assignments for kL=1: E1c ~ (1',1), E2c ~ (1,3), E3c ~ (1',3); kL=2: (1',0),(1,2),(1',2)
    # does enumerated set contain the paper's exact field content?
    def has_content(m, content):
        # content must be matchable to classes via variants
        for perm in itertools.permutations(content):
            if all(c in e["variants"] for c, e in zip(perm, m["e"])): return True
        return False
    p1 = [("1'", 1), ("1", 3), ("1'", 3)]; p2 = [("1'", 0), ("1", 2), ("1'", 2)]
    c1 = any(m["group"] == "S4" and m["RL"] == "3" and m["kL"] == 1 and has_content(m, p1) for m in models)
    c2 = any(m["group"] == "S4" and m["RL"] == "3" and m["kL"] == 2 and has_content(m, p2) for m in models)
    check("enumeration contains Penedo Model I full field content (E^c ~ 1'k1,1k3,1'k3)", c1)
    check("enumeration contains Penedo Model II full field content (E^c ~ 1'k0,1k2,1'k2)", c2)
    for kL_, pm, nm in ((1, mI, "I"), (2, mII, "II")):
        key = [m for m in models if m["group"] == "S4" and m["RL"] == "3" and m["kL"] == kL_ and
               has_content(m, p1 if kL_ == 1 else p2)]
        if key:
            print(f"    Penedo Model {nm}: enumerated (n_i)={[e['n'] for e in key[0]['e']]}, n_nu={key[0]['n_nu']}, P_net={key[0]['P_net']}, "
                  f"P_net_complex={key[0]['P_net_complex']}")
            val[f"penedo_{nm}_census"] = dict(n_i=[e['n'] for e in key[0]['e']], n_nu=key[0]['n_nu'], P_net=key[0]['P_net'])
    out["validation"] = val
    # callable vectorisation test over whole census
    bms = build_models(); tt = sample_tau(7)
    bad = 0
    for m in bms:
        c = np.ones(m["n_nu"], complex)
        a = m["M_nu"](tt, c); b = np.stack([m["M_nu"](t, c) for t in tt])
        e = m["M_e"](tt, [np.ones(n) for (_, _, n) in m["e"]]); e1 = np.stack([m["M_e"](t, [np.ones(n) for (_, _, n) in m["e"]]) for t in tt])
        bad += int(np.abs(a-b).max() > 1e-10 or np.abs(e-e1).max() > 1e-10 or a.shape != (7, 3, 3) or e.shape != (7, 3, 3))
    check("callables vectorised over tau, shapes (N,3,3) for all models", bad == 0, f"({len(bms)} models)")
    os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
    out["checks"] = [dict(name=n, passed=p, detail=t) for n, p, t in REPORT]
    out["convention"] = "Y_k(gamma tau)=(c tau+d)^k rho_k Y_k; fields (c tau+d)^{-k} rho psi; invariants R^T W=W; M_e rows=E^c, cols=L"
    out["runtime_s"] = time.time()-t0
    with open(os.path.join(HERE, "results", "census_generator.json"), "w") as f:
        json.dump(out, f, indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
    npass = sum(p for _, p, _ in REPORT)
    print(f"SUMMARY: {npass}/{len(REPORT)} checks passed; runtime {time.time()-t0:.1f}s; wrote results/census_generator.json")


if __name__ == "__main__":
    main()
