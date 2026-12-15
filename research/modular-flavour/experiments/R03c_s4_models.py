"""R03c -- minimal S4 modular lepton models of Penedo & Petcov, arXiv:1806.11040, vs neutrino data. FROZEN protocol.
Run: .venv/bin/python experiments/R03c_s4_models.py  -> results/R03c_s4.json

=== STEP 1: models defined in the paper (read from the PDF, pdftotext + page images; NOT from memory) ===
Sec.3: W = alpha E^c L Hd f_E(Y2,Y3') + (g/Lambda) L Hu L Hu f_W(Y2,Y3')                      (25)
 Only TWO models are defined (both Weinberg operator, NO see-saw, NO flavons, Hu,Hd trivial, k_u=k_d=0, L in 3 or 3'):
 Model I  (k_L=1; k_Ec = 1,3,3; rho_Ec = 1',1,1' for L~3 [or 1,1',1 for L~3']):
   W^I = a E1c(L Y3')_1 Hd + b E2c(L Y3'^2)_1 Hd + c E3c(L Y2 Y3')_1 Hd + (g1/Lambda)(L^2 Y2)_1 Hu^2     (30)
   M_nu^I = (2 g1 vu^2/Lambda) [[0,Y2,Y1],[Y2,Y1,0],[Y1,0,Y2]]                                  (31)
   M_e^I = vd * ( rows: a(Y3,Y5,Y4) ; b(Y1Y4-Y2Y5, Y1Y3-Y2Y4, Y1Y5-Y2Y3) ; c(Y1Y4+Y2Y5, Y1Y3+Y2Y4, Y1Y5+Y2Y3) )^dagger   (32)
   paper: parameters alpha,beta,gamma,tau (g1 = global factor); paper says it does NOT fit data (benchmark eq 33 fails s12,s13).
 Model II (k_L=2; k_Ec = 0,2,2): same charged-lepton matrix  M_e^II = M_e^I                      (text after Table 4)
   W^II (35) = (1/Lambda)[ g Y1Y2(L1^2+2L2L3) + g'(Y1^2(L2^2+2L1L3)+Y2^2(L3^2+2L2L3)) + g''((Y1Y4-Y2Y5)(L1^2-L2L3)
                + (Y1Y5-Y2Y3)(L2^2-L1L3) + (Y1Y3-Y2Y4)(L3^2-L1L2)) ] Hu^2
   M_nu^II = (2 g' vu^2/Lambda) [ [[(g/g')Y1Y2, Y2^2, Y1^2],[Y2^2, Y1^2, (g/g')Y1Y2],[Y1^2,(g/g')Y1Y2,Y2^2]]
              + (1/2)(g''/g') [[2(Y1Y4-Y2Y5), -(Y1Y3-Y2Y4), -(Y1Y5-Y2Y3)],[-(Y1Y3-Y2Y4), 2(Y1Y5-Y2Y3), -(Y1Y4-Y2Y5)],
                                [-(Y1Y5-Y2Y3), -(Y1Y4-Y2Y5), 2(Y1Y3-Y2Y4)]] ]                      (36)
   paper: parameters alpha,beta,gamma,g/g',g''/g',tau; successful benchmarks (37),(38), NO.
 Lagrangian (27): -(1/2) M_nu nu nu - M_e e_L e_R ; M_e = vd lambda^dagger  => M_e M_e^dag = lambda^dag lambda (L basis).
 Modular forms: Y1..Y5 from modular_s4.Y_forms (eta-based eq 19,22). The kappa=-3/2 rescaling of the triplet (modular_s4 header) is a
 common factor of every M_e row and multiplies g''/g' only -> absorbed in beta/alpha.. and g''/g': NO effect on this analysis.

=== STEP 2: both paper models are implemented (they are the only two; fewest-parameter = Model I). ===
 Real parameters after field redefinitions: alpha,beta,gamma made real >0 by rephasing E^c, one is a global factor; the two ratios are
 FIXED by me/mmu, mmu/mtau (solved exactly per tau, see solve_weights). Global complex factor of M_nu (phase + scale) drops out of the
 dimensionless observables (scale set by Delta m^2 for Sum m).  Model I: P=2 (Re tau, Im tau).  Model II: P=6 (tau, g/g', g''/g').
 Jacobian rank of map params -> observables is computed numerically (jac_rank).
 Charged-lepton solve: with K the 3x3 matrix of eq (32) (rows i=alpha,beta,gamma), weights w_i=(alpha_i)^2:
   lambda^dag lambda = sum_i w_i k_i^dag k_i. Invariants fixed by the mass ratios: with p_i = w_i |k_i|^2, sum p =1,
   prod: p1p2p3 Q = s3, sum_{i<j} p_i p_j S_ij = s2  (S_ij = sin^2 angle(k_i,k_j), Q=|det K|^2/prod|k_i|^2). Roots found around the
   6 'one weight dominant' branches (3 choices of dominant i x 2 quadratic roots) = discrete root choices (root = 0..5).
   Roots with two comparable weights are NOT searched (caveat).

=== STEP 3 FROZEN PROTOCOL (fixed before running; not altered after) ===
 Calibration set = first min(P,4) of (s13^2, r, s12^2, s23^2): Model I -> (s13^2, r); Model II -> (s13^2, r, s12^2, s23^2).
 Held out: the rest, delta (212+-34 deg), Sum m (<0.12 eV), lightest mass, Majorana phases (no data).
 Search: 300 random starts of vectorised Levenberg-Marquardt per (row permutation [6] x ordering [2]), each start with a random valid
 charged-lepton root; tau in fundamental domain (|Re|<=.5,|tau|>=1,Im<=3) by smooth parametrisation; then extended polish iterations.
 Ordering option: NO: m1<m2<m3 (r=(m2^2-m1^2)/(m3^2-m1^2)); IO: m3<m1<m2 (r=(m2^2-m1^2)/(m1^2-m3^2)); same target r for IO (approximate).
 NOTE row permutations: PMNS rows are ordered by charged-lepton mass (physical = identity perm); the 5 other perms are protocol-literal extras
 (they correspond to a different assignment of eigenvectors to e,mu,tau) and are reported separately.
 Near-optimal = chi2_cal<4. Clusters = single linkage in (perm,order,root,tau) with |dtau|<0.05 (model II: a 2-dim valley may link them).
 Cluster 'passes' (STRICT, primary) if its best-chi2 member has all held-out predictions within 3 sigma (delta circular |d|<=102 deg, Sum<0.12 eV,
 Model I also s12^2,s23^2 within 3 sigma); 'any-member' lenient flag also reported. PASS = chi2_cal(best)<4 AND >=1 cluster passes (strict).
 Control: same pipeline (same root/perm/order options, same sampling of tau,u,v) but Y1..Y5 replaced by random complex gaussian numbers;
 fraction of N random samples (S4 vs random) in which ANY option is within 3 sigma on all calibrated observables.
"""
import sys, os, json, time, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import modular_s4 as S4

T0 = time.time()
RNG = np.random.default_rng(20260314)
ME_MMU = 0.51099895/105.6583755
MMU_MTAU = 105.6583755/1776.93
_e2 = MMU_MTAU**2; _e1 = ME_MMU**2*_e2; _e3 = 1.0; _tot = _e1+_e2+_e3
S2T = (_e1*_e2+_e1*_e3+_e2*_e3)/_tot**2
S3T = _e1*_e2*_e3/_tot**3
DM31 = 2.513e-3
R0 = 7.49e-5/DM31
DATA = {"r": (R0, R0*np.hypot(0.19/7.49, 0.020/2.513)), "s12": (0.308, 0.0115), "s13": (0.02215, 0.00057),
        "s23": (0.470, 0.015), "delta": (212.0, 34.0)}
SUM_BOUND = 0.12
PERMS = np.array(list(itertools.permutations(range(3))))
COLS = np.array([[0, 1, 2], [1, 2, 0]])   # NO, IO column orders (columns sorted by ascending mass)
OBS_ORDER = ["s13", "r", "s12", "s23"]
MODELS = {"I": {"P": 2, "cal": ["s13", "r"]}, "II": {"P": 6, "cal": ["s13", "r", "s12", "s23"]}}


# ---------------- charged leptons ----------------
def build_K(Y):
    Y1, Y2, Y3, Y4, Y5 = Y
    K = np.stack([np.stack([Y3, Y5, Y4], -1),
                  np.stack([Y1*Y4-Y2*Y5, Y1*Y3-Y2*Y4, Y1*Y5-Y2*Y3], -1),
                  np.stack([Y1*Y4+Y2*Y5, Y1*Y3+Y2*Y4, Y1*Y5+Y2*Y3], -1)], -2)
    return K


def H_from_w(K, w):
    return np.einsum('ni,nia,nib->nab', w, K.conj(), K)


def solve_weights(K, root):
    """returns p (N,3) with sum 1 (p_i = w_i|k_i|^2), valid mask."""
    N = K.shape[0]; idx = np.arange(N)
    n2 = (np.abs(K)**2).sum(-1)
    G = np.einsum('nia,nja->nij', K, K.conj())
    S = 1-np.abs(G)**2/(n2[:, :, None]*n2[:, None, :])
    Q = np.abs(np.linalg.det(K))**2/np.prod(n2, 1)
    b = root//2; sg = root % 2; j = (b+1) % 3; k = (b+2) % 3
    Sbj = S[idx, b, j]; Sbk = S[idx, b, k]; Sjk = S[idx, j, k]
    with np.errstate(all='ignore'):
        P0 = S3T/Q
        disc = S2T**2-4*Sbj*Sbk*P0
        ok = (disc > 0) & (Sbj > 1e-12) & (Sbk > 1e-12) & (Q > 1e-14)
        sq = np.sqrt(np.where(ok, disc, 0))
        tj = (S2T+np.where(sg == 0, 1, -1)*sq)/(2*Sbj)
        ok &= (tj > 0)
        tj = np.where(ok, tj, 1e-3); tk = np.where(ok, P0/tj, 1e-3)
        x = np.log(tj); y = np.log(tk)
        for _ in range(25):
            tj = np.exp(x); tk = np.exp(y); pb = 1-tj-tk
            bad = pb <= 1e-9
            pb = np.where(bad, 1e-9, pb)
            lin = tj*Sbj+tk*Sbk
            A = pb*lin+tj*tk*Sjk
            F1 = np.log(pb)+x+y+np.log(Q)-np.log(S3T)
            F2 = np.log(np.maximum(A, 1e-300))-np.log(S2T)
            a11 = 1-tj/pb; a12 = 1-tk/pb
            dAx = -tj*lin+pb*tj*Sbj+tj*tk*Sjk; dAy = -tk*lin+pb*tk*Sbk+tj*tk*Sjk
            a21 = dAx/A; a22 = dAy/A
            det = a11*a22-a12*a21
            dx = -(F1*a22-a12*F2)/det; dy = -(a11*F2-a21*F1)/det
            dx = np.clip(np.nan_to_num(dx), -2, 2); dy = np.clip(np.nan_to_num(dy), -2, 2)
            x = x+dx; y = y+dy
        tj = np.exp(x); tk = np.exp(y); pb = 1-tj-tk
        lin = tj*Sbj+tk*Sbk; A = pb*lin+tj*tk*Sjk
        F1 = np.log(np.maximum(pb, 1e-300))+x+y+np.log(Q)-np.log(S3T); F2 = np.log(np.maximum(A, 1e-300))-np.log(S2T)
        ok &= (np.abs(F1) < 1e-8) & (np.abs(F2) < 1e-8) & (pb > 0) & np.isfinite(F1+F2)
    p = np.zeros((N, 3)); p[idx, b] = pb; p[idx, j] = tj; p[idx, k] = tk
    return p, ok, n2


def charged_U(K, root):
    p, ok, n2 = solve_weights(K, root)
    w = p/n2
    H = H_from_w(K, np.where(ok[:, None], w, 1.0))
    ev, U = np.linalg.eigh(H)
    return U, ev, ok


# ---------------- neutrinos ----------------
def Mnu_I(Y):
    Y1, Y2 = Y[0], Y[1]; z = np.zeros_like(Y1)
    return np.stack([np.stack([z, Y2, Y1], -1), np.stack([Y2, Y1, z], -1), np.stack([Y1, z, Y2], -1)], -2)


def Mnu_II(Y, u, v):
    Y1, Y2, Y3, Y4, Y5 = Y
    a = Y1*Y4-Y2*Y5; b = Y1*Y3-Y2*Y4; c = Y1*Y5-Y2*Y3
    A = np.stack([np.stack([u*Y1*Y2, Y2**2, Y1**2], -1), np.stack([Y2**2, Y1**2, u*Y1*Y2], -1),
                  np.stack([Y1**2, u*Y1*Y2, Y2**2], -1)], -2)
    B = np.stack([np.stack([2*a, -b, -c], -1), np.stack([-b, 2*c, -a], -1), np.stack([-c, -a, 2*b], -1)], -2)
    return A+0.5*v[:, None, None]*B


def takagi(M):
    H = M@M.conj().transpose(0, 2, 1)
    d, V = np.linalg.eigh(H)
    D = np.einsum('nia,nij,nja->na', V.conj(), M, V.conj())
    Vp = V*np.exp(0.5j*np.angle(D))[:, None, :]
    return np.abs(D), Vp


def pmns(Y, model, u=None, v=None, root=None, w=None):
    """returns U (N,3,3) [rows e,mu,tau by charged mass; columns by ascending nu mass], m (N,3) ascending, valid"""
    K = build_K(Y)
    if w is None:
        Ue, ev, ok = charged_U(K, root)
    else:
        ev, Ue = np.linalg.eigh(H_from_w(K, w)); ok = np.ones(K.shape[0], bool)
    M = Mnu_I(Y) if model == "I" else Mnu_II(Y, u, v)
    M = M/np.maximum(np.abs(M).max((1, 2)), 1e-300)[:, None, None]
    m, V = takagi(M)
    return Ue.conj().transpose(0, 2, 1)@V, m, ok, ev


def observables(U, m, perm, order):
    N = U.shape[0]; n = np.arange(N)
    rows = PERMS[perm]; cols = COLS[order]
    Uo = U[n[:, None, None], rows[:, :, None], cols[:, None, :]]
    mo = m[n[:, None], cols]
    a2 = np.abs(Uo)**2
    s13 = a2[:, 0, 2]; s12 = a2[:, 0, 1]/(1-s13); s23 = a2[:, 1, 2]/(1-s13)
    with np.errstate(all='ignore'):
        r = (mo[:, 1]**2-mo[:, 0]**2)/np.abs(mo[:, 2]**2-mo[:, 0]**2)
        S12, C12, S23, C23, S13, C13 = np.sqrt(s12), np.sqrt(1-s12), np.sqrt(s23), np.sqrt(1-s23), np.sqrt(s13), np.sqrt(1-s13)
        J = np.imag(Uo[:, 0, 0]*Uo[:, 1, 1]*Uo[:, 0, 1].conj()*Uo[:, 1, 0].conj())
        den = S12*C12*S23*C23*S13
        cd = (S12**2*S23**2+C12**2*C23**2*S13**2-a2[:, 2, 0])/(2*den)
        sd = J/(den*C13**2)
        delta = np.mod(np.arctan2(sd, cd), 2*np.pi)
        a21 = np.mod(2*np.angle(Uo[:, 0, 0].conj()*Uo[:, 0, 1]), 2*np.pi)
        a31 = np.mod(2*(np.angle(Uo[:, 0, 0].conj()*Uo[:, 0, 2])+delta), 2*np.pi)
        scale = np.sqrt(DM31/np.abs(mo[:, 2]**2-mo[:, 0]**2))
    return {"s13": s13, "s12": s12, "s23": s23, "r": r, "delta": np.degrees(delta), "a21": np.degrees(a21),
            "a31": np.degrees(a31), "sum": scale*mo.sum(1), "m_light": scale*mo.min(1), "m": scale[:, None]*mo}


def cal_resid(o, cal):
    return np.stack([(o[k]-DATA[k][0])/DATA[k][1] for k in cal], -1)


# ---------------- parametrisation ----------------
def theta_to_params(th, model):
    x = 0.5*np.sin(th[:, 0]); ymin = np.sqrt(1-x**2)
    y = ymin+(3-ymin)*(0.5+0.5*np.sin(th[:, 1]))
    tau = x+1j*y
    if model == "I":
        return tau, None, None
    u = np.exp(th[:, 2]+1j*th[:, 3]); v = np.exp(th[:, 4]+1j*th[:, 5])
    return tau, u, v


def params_to_theta(tau, u, v, model):
    x = tau.real; y = tau.imag; ymin = np.sqrt(1-x**2)
    fx = np.arcsin(np.clip(2*x, -1, 1)); fy = np.arcsin(np.clip(2*(y-ymin)/(3-ymin)-1, -1, 1))
    th = [fx, fy]
    if model == "II":
        th += [np.log(np.abs(u)), np.angle(u), np.log(np.abs(v)), np.angle(v)]
    return np.stack(th, -1)


def sample_params(N, model, rng):
    x = rng.uniform(-.5, .5, N); ymin = np.sqrt(1-x**2); y = ymin+(3-ymin)*rng.uniform(0, 1, N)**2
    tau = x+1j*y
    if model == "I":
        return tau, None, None
    u = 10**rng.uniform(-1.5, 1.5, N)*np.exp(2j*np.pi*rng.uniform(size=N))
    v = 10**rng.uniform(-1.5, 1.5, N)*np.exp(2j*np.pi*rng.uniform(size=N))
    return tau, u, v


def resid_fn(th, model, perm, order, root, cal):
    tau, u, v = theta_to_params(th, model)
    Y = S4.Y_forms(tau)
    U, m, ok, _ = pmns(Y, model, u, v, root)
    o = observables(U, m, perm, order)
    R = cal_resid(o, cal)
    bad = ~ok | ~np.all(np.isfinite(R), -1)
    R = np.where(bad[:, None], 1e3, np.clip(R, -1e3, 1e3))
    return R, o


def lm(th, model, perm, order, root, cal, nit):
    N, d = th.shape
    lam = np.full(N, 1e-2)
    R, _ = resid_fn(th, model, perm, order, root, cal); f = (R**2).sum(-1)
    h = 1e-6
    for it in range(nit):
        J = np.zeros((N, R.shape[1], d))
        for k in range(d):
            t2 = th.copy(); t2[:, k] += h
            R2, _ = resid_fn(t2, model, perm, order, root, cal)
            J[:, :, k] = (R2-R)/h
        JTJ = np.einsum('nri,nrj->nij', J, J); g = np.einsum('nri,nr->ni', J, R)
        dg = np.einsum('nii->ni', JTJ)
        A = JTJ+lam[:, None, None]*(np.eye(d)[None]*(dg[:, :, None]+1e-8))
        try:
            step = -np.linalg.solve(A, g[:, :, None])[:, :, 0]
        except np.linalg.LinAlgError:
            step = -g*1e-3
        step = np.clip(np.nan_to_num(step), -1.0, 1.0)
        thn = th+step
        Rn, _ = resid_fn(thn, model, perm, order, root, cal); fn = (Rn**2).sum(-1)
        acc = fn < f
        th = np.where(acc[:, None], thn, th); R = np.where(acc[:, None], Rn, R); f = np.where(acc, fn, f)
        lam = np.where(acc, np.maximum(lam*0.3, 1e-9), np.minimum(lam*5, 1e8))
    return th, f


# ---------------- validation of building blocks ----------------
def validate():
    out = {}
    # (a) observable extraction vs PDG construction
    rng = np.random.default_rng(5)
    errs = []
    for _ in range(200):
        t12, t13, t23 = rng.uniform(0.1, 1.4, 3); d, a, b = rng.uniform(0, 2*np.pi, 3)
        c12, s12, c13, s13, c23, s23 = np.cos(t12), np.sin(t12), np.cos(t13), np.sin(t13), np.cos(t23), np.sin(t23)
        Uc = np.array([[c12*c13, s12*c13, s13*np.exp(-1j*d)],
                       [-s12*c23-c12*s23*s13*np.exp(1j*d), c12*c23-s12*s23*s13*np.exp(1j*d), s23*c13],
                       [s12*s23-c12*c23*s13*np.exp(1j*d), -c12*s23-s12*c23*s13*np.exp(1j*d), c23*c13]])
        Uc = np.diag(np.exp(1j*rng.uniform(0, 6.28, 3)))@Uc@np.diag([1, np.exp(1j*a/2), np.exp(1j*b/2)])
        o = observables(Uc[None], np.array([[1., 2., 3.]]), np.array([0]), np.array([0]))
        errs.append(max(abs(o["s12"][0]-s12**2), abs(o["s13"][0]-s13**2), abs(o["s23"][0]-s23**2),
                        abs(((o["delta"][0]-np.degrees(d)+180) % 360)-180)/100, abs(((o["a21"][0]-np.degrees(a)+180) % 360)-180)/100,
                        abs(((o["a31"][0]-np.degrees(b)+180) % 360)-180)/100))
    out["observable_extraction_max_err"] = float(max(errs))
    # (b) charged-lepton root solver reproduces mass ratios
    tau, u, v = sample_params(3000, "II", np.random.default_rng(6))
    K = build_K(S4.Y_forms(tau)); maxerr = 0; nvalid = 0
    for root in range(6):
        Ue, ev, ok = charged_U(K, root)
        r1 = np.sqrt(ev[:, 0]/ev[:, 1]); r2 = np.sqrt(ev[:, 1]/ev[:, 2])
        e = np.maximum(np.abs(r1/ME_MMU-1), np.abs(r2/MMU_MTAU-1))[ok]
        maxerr = max(maxerr, float(e.max())) if ok.any() else maxerr; nvalid += int(ok.sum())
    out["charged_root_max_rel_err"] = maxerr; out["charged_roots_valid_of_18000"] = nvalid
    # (c) paper benchmark eq (38) with paper's alpha,beta,gamma (not part of the frozen protocol)
    tau = np.array([0.35+0.85j]); Y = S4.Y_forms(tau)
    res = {}
    for kap in (1.0, -1.5, -2/3):
        Yk = np.concatenate([Y[:2], kap*Y[2:]])
        w = np.array([[0.12**2, 1.0, (4.5e-4)**2]])
        U, m, ok, ev = pmns(Yk, "II", np.array([15.1+7.7j]), np.array([-0.40-1.08j]), w=w)
        o = observables(U, m, np.array([0]), np.array([0]))
        res[f"kappa={kap:.3f}"] = {k: float(o[k][0]) for k in ("s12", "s13", "s23", "r", "delta", "a21", "a31")}
        res[f"kappa={kap:.3f}"]["me_mmu"] = float(np.sqrt(ev[0, 0]/ev[0, 1])); res[f"kappa={kap:.3f}"]["mmu_mtau"] = float(np.sqrt(ev[0, 1]/ev[0, 2]))
    res["paper_eq38"] = {"s12": 0.278, "s13": 0.021, "s23": 0.480, "r": 0.0296, "delta_deg": 1.37*180, "a21_deg": 0.25*180,
                         "a31_deg": 1.22*180, "me_mmu": 0.0045, "mmu_mtau": 0.0557}
    out["paper_benchmark_check"] = res
    return out


# ---------------- Jacobian rank ----------------
def jac_rank(model, tau, u, v, root, perm, order):
    npar = 2 if model == "I" else 6
    def f(p):
        t = np.array([p[0]+1j*p[1]])
        uu = np.array([p[2]+1j*p[3]]) if model == "II" else None
        vv = np.array([p[4]+1j*p[5]]) if model == "II" else None
        U, m, ok, _ = pmns(S4.Y_forms(t), model, uu, vv, np.array([root]))
        o = observables(U, m, np.array([perm]), np.array([order]))
        return np.array([o[k][0] for k in ("r", "s12", "s13", "s23", "delta", "a21", "a31")])
    p0 = np.array([tau.real, tau.imag] + ([u.real, u.imag, v.real, v.imag] if model == "II" else []))
    sig = np.array([DATA["r"][1], 0.0115, 0.00057, 0.015, 34., 60., 60.])
    h = 1e-6; J = np.zeros((7, npar))
    for k in range(npar):
        dp = np.zeros(npar); dp[k] = h
        d = f(p0+dp)-f(p0-dp)
        d[4:] = (d[4:]+180) % 360-180
        J[:, k] = d/(2*h)/sig
    out = {}
    for name, rows in (("5_dimless_obs(r,s12,s13,s23,delta)", slice(0, 5)), ("7_incl_Majorana", slice(0, 7))):
        sv = np.linalg.svd(J[rows], compute_uv=False)
        out[name] = {"rank": int((sv > 1e-6*sv.max()).sum()), "singular_values": [float(x) for x in sv]}
    return out


# ---------------- held-out evaluation ----------------
def heldout_check(o, model):
    dd = abs(((o["delta"]-DATA["delta"][0]+180) % 360)-180)
    chk = {"delta": bool(dd <= 3*DATA["delta"][1]), "sum": bool(o["sum"] < SUM_BOUND)}
    if model == "I":
        chk["s12"] = bool(abs(o["s12"]-DATA["s12"][0]) <= 3*DATA["s12"][1])
        chk["s23"] = bool(abs(o["s23"]-DATA["s23"][0]) <= 3*DATA["s23"][1])
    return chk


def run_model(model, nstart=300, nit=60, npolish=40):
    cal = MODELS[model]["cal"]; rng = np.random.default_rng(1000+len(model))
    t0 = time.time()
    results = []   # list of dicts per final point
    for pi in range(6):
        for order in (0, 1):
            # starts with valid random root
            th_list = []; root_list = []
            while sum(len(x) for x in th_list) < nstart:
                tau, u, v = sample_params(2*nstart, model, rng)
                K = build_K(S4.Y_forms(tau)); roots = rng.integers(0, 6, 2*nstart)
                ok = np.zeros(2*nstart, bool)
                for r_ in range(6):
                    _, o_, _n = solve_weights(K[roots == r_], np.full((roots == r_).sum(), r_)) if (roots == r_).any() else (0, np.zeros(0, bool), 0)
                    ok[roots == r_] = o_
                th_list.append(params_to_theta(tau[ok], None if u is None else u[ok], None if v is None else v[ok], model)); root_list.append(roots[ok])
            th = np.concatenate(th_list)[:nstart]; roots = np.concatenate(root_list)[:nstart]
            pm = np.full(nstart, pi); od = np.full(nstart, order)
            th, f = lm(th, model, pm, od, roots, cal, nit)
            th, f = lm(th, model, pm, od, roots, cal, npolish)     # polish
            R, o = resid_fn(th, model, pm, od, roots, cal)
            tau, u, v = theta_to_params(th, model)
            for i in range(nstart):
                results.append({"perm": pi, "order": order, "root": int(roots[i]), "chi2": float(f[i]), "tau": complex(tau[i]),
                                "u": None if u is None else complex(u[i]), "v": None if v is None else complex(v[i]),
                                "obs": {k: float(o[k][i]) for k in ("s12", "s13", "s23", "r", "delta", "a21", "a31", "sum", "m_light")},
                                "m": [float(x) for x in o["m"][i]]})
        print(f"  model {model}: perm {pi} done t={time.time()-t0:.0f}s", flush=True)
    return results


def cluster(pts, rad=0.05):
    n = len(pts); par = list(range(n))
    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for i in range(n):
        for j in range(i+1, n):
            a, b = pts[i], pts[j]
            if a["perm"] == b["perm"] and a["order"] == b["order"] and a["root"] == b["root"] and abs(a["tau"]-b["tau"]) < rad:
                par[find(i)] = find(j)
    groups = {}
    for i in range(n): groups.setdefault(find(i), []).append(i)
    return list(groups.values())


def summarize(model, results):
    cal = MODELS[model]["cal"]
    out = {"calibration": cal, "P": MODELS[model]["P"], "n_starts_total": len(results)}
    tab = {}
    for pi in range(6):
        for od in (0, 1):
            sel = [r for r in results if r["perm"] == pi and r["order"] == od]
            c = np.array([r["chi2"] for r in sel])
            b = sel[int(np.argmin(c))]
            roots_hit = sorted(set(r["root"] for r in sel if r["chi2"] < 4))
            tab[f"perm{tuple(int(x) for x in PERMS[pi])}_{'NO' if od == 0 else 'IO'}"] = {
                "best_chi2": float(c.min()), "n_below_4": int((c < 4).sum()), "best_root": b["root"], "roots_with_chi2<4": roots_hit,
                "physical_identity_perm": bool(pi == 0)}
    out["best_chi2_per_option"] = tab
    allc = np.array([r["chi2"] for r in results]); ib = int(np.argmin(allc)); best = results[ib]
    out["best_overall"] = {k: (v if not isinstance(v, complex) else [v.real, v.imag]) for k, v in best.items()}
    out["best_overall"]["perm_tuple"] = [int(x) for x in PERMS[best["perm"]]]
    out["n_discrete_options_with_valid_starts"] = len(set((r["perm"], r["order"], r["root"]) for r in results))
    # NO-primary best, identity perm best
    for name, f in (("best_NO", lambda r: r["order"] == 0), ("best_identity_perm_NO", lambda r: r["order"] == 0 and r["perm"] == 0),
                    ("best_identity_perm_IO", lambda r: r["order"] == 1 and r["perm"] == 0)):
        s = [r for r in results if f(r)]; bb = min(s, key=lambda r: r["chi2"]); out[name] = {"chi2": bb["chi2"], "obs": bb["obs"], "tau": [bb["tau"].real, bb["tau"].imag]}
    near = [r for r in results if r["chi2"] < 4]
    out["n_near_optimal_points"] = len(near)
    clusters_out = []
    if near:
        groups = cluster(near)
        for g in groups:
            mem = [near[i] for i in g]; bm = min(mem, key=lambda r: r["chi2"])
            keys = ["delta", "sum", "m_light", "a21", "a31", "s12", "s23", "s13", "r"]
            spread = {k: [float(min(m_["obs"][k] for m_ in mem)), float(max(m_["obs"][k] for m_ in mem))] for k in keys}
            chk_best = heldout_check(bm["obs"], model)
            chk_any = [heldout_check(m_["obs"], model) for m_ in mem]
            any_ok = any(all(c.values()) for c in chk_any)
            clusters_out.append({"perm": [int(x) for x in PERMS[bm["perm"]]], "identity_perm": bool(bm["perm"] == 0),
                                 "order": "NO" if bm["order"] == 0 else "IO", "root": bm["root"], "n_members": len(mem),
                                 "best_chi2": bm["chi2"], "tau_best": [bm["tau"].real, bm["tau"].imag],
                                 "tau_range": [[float(min(m_["tau"].real for m_ in mem)), float(max(m_["tau"].real for m_ in mem))],
                                               [float(min(m_["tau"].imag for m_ in mem)), float(max(m_["tau"].imag for m_ in mem))]],
                                 "best_member_obs": bm["obs"], "heldout_spread": spread, "heldout_check_best_member": chk_best,
                                 "strict_pass": bool(all(chk_best.values())), "any_member_pass": bool(any_ok),
                                 "frac_members_all_heldout_ok": float(np.mean([all(c.values()) for c in chk_any]))})
        clusters_out.sort(key=lambda c: c["best_chi2"])
    out["n_clusters"] = len(clusters_out)
    out["clusters"] = clusters_out[:60]
    out["n_clusters_identity_perm"] = sum(c["identity_perm"] for c in clusters_out)
    out["n_clusters_NO"] = sum(c["order"] == "NO" for c in clusters_out)
    out["best_chi2"] = float(allc.min())
    out["chi2_below_4"] = bool(allc.min() < 4)
    out["any_cluster_strict_pass"] = any(c["strict_pass"] for c in clusters_out)
    out["any_cluster_any_member_pass"] = any(c["any_member_pass"] for c in clusters_out)
    out["identity_perm_only_strict_pass"] = any(c["strict_pass"] and c["identity_perm"] for c in clusters_out)
    out["PASS_frozen(strict)"] = bool(out["chi2_below_4"] and out["any_cluster_strict_pass"])
    return out


def control(model, N, rng):
    cal = MODELS[model]["cal"]; res = {}
    for kind in ("S4", "random_Y"):
        t0 = time.time(); hits = 0; tot = 0; per_opt = np.zeros((6, 2)); nv = 0
        for ch in range(N//20000):
            n = 20000
            tau, u, v = sample_params(n, model, rng)
            if kind == "S4":
                Y = S4.Y_forms(tau)
            else:
                Y = rng.normal(size=(5, n))+1j*rng.normal(size=(5, n))
            any_ = np.zeros(n, bool)
            for root in range(6):
                U, m, ok, _ = pmns(Y, model, u, v, np.full(n, root))
                for pi in range(6):
                    for od in (0, 1):
                        o = observables(U, m, np.full(n, pi), np.full(n, od))
                        with np.errstate(all='ignore'):
                            good = ok & np.all(np.abs(cal_resid(o, cal)) < 3, -1)
                        any_ |= good; per_opt[pi, od] += good.sum()
                nv += ok.sum()
            hits += any_.sum(); tot += n
        res[kind] = {"N": tot, "frac_any_option_within_3sigma_all_cal": hits/tot, "n_hits": int(hits),
                     "frac_valid_root_evaluations": nv/(6.0*tot), "per_option_hits(perm x [NO,IO])": per_opt.astype(int).tolist(),
                     "seconds": time.time()-t0}
    res["ratio_S4_over_random"] = (res["S4"]["frac_any_option_within_3sigma_all_cal"]/res["random_Y"]["frac_any_option_within_3sigma_all_cal"]
                                   if res["random_Y"]["n_hits"] > 0 else None)
    return res


if __name__ == "__main__":
    out = {"protocol": "frozen, see module docstring", "data": {k: list(v) for k, v in DATA.items()},
           "charged_ratio_targets": {"me/mmu": ME_MMU, "mmu/mtau": MMU_MTAU}}
    out["validation"] = validate(); print(json.dumps(out["validation"], indent=1), flush=True)
    for model in ("I", "II"):
        res = run_model(model)
        s = summarize(model, res)
        b = min(res, key=lambda r: r["chi2"])
        pt = b
        u = pt["u"]; v = pt["v"]
        s["jacobian"] = {
            "at_best_fit": jac_rank(model, pt["tau"], u if u is not None else 0, v if v is not None else 0, pt["root"], pt["perm"], pt["order"])}
        tg, ug, vg = sample_params(1, model, np.random.default_rng(77))
        s["jacobian"]["generic_point"] = jac_rank(model, tg[0], None if ug is None else ug[0], None if vg is None else vg[0], 0, 0, 0)
        s["seconds_search"] = time.time()-T0
        out[f"model_{model}"] = s
        print(f"model {model}: best chi2 {s['best_chi2']:.3f}, clusters {s['n_clusters']}, PASS {s['PASS_frozen(strict)']}, t={time.time()-T0:.0f}s", flush=True)
        json.dump(out, open(os.path.join(HERE, "..", "results", "R03c_s4.json"), "w"), indent=1, default=float)
    for model in ("I", "II"):
        out[f"model_{model}"]["random_control"] = control(model, 600000, np.random.default_rng(99))
        print(model, json.dumps(out[f"model_{model}"]["random_control"]["ratio_S4_over_random"]), flush=True)
    out["seconds_total"] = time.time()-T0
    json.dump(out, open(os.path.join(HERE, "..", "results", "R03c_s4.json"), "w"), indent=1, default=float)
    print("done", out["seconds_total"])
