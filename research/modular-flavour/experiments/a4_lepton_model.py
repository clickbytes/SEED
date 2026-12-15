"""Minimal A4 modular-invariant lepton model, Feruglio arXiv:1706.08749v2 ("Are neutrino masses modular forms?").

Equations used (numbers = paper's), read from the arXiv PDF:
 (28) Y_i(tau) via eta'/eta; (30) Y2^2 + 2 Y1 Y3 = 0; Y(-1/tau)=tau^2 rho(S) Y, Y(tau+1)=rho(T) Y
      rho(S)=1/3[[-1,2,2],[2,-1,2],[2,2,-1]], rho(T)=diag(1,w,w^2)   (all in modular_a4.py)
 Section 3.1.4 "Example 3: no flavons" -- the MINIMAL model (only the modulus, no flavon):
   Table 6: E1c,E2c,E3c ~ 1,1'',1' ; N^c, L ~ 3 ; Hd,Hu ~ 1 ; weights k_E=k_N=k_L=1, k_u=k_d=0.
 (50) we = alpha E1c Hd (L Y)_1 + beta E2c Hd (L Y)_1' + gamma E3c Hd (L Y)_1'' ;
      w_nu = g (N^c Hu L Y)_1 + Lambda (N^c N^c Y)_1
 (51) w = E^cT Ye Hd L + N^cT Ynu Hu L + N^cT M_R N^c
      Ye  = [[a Y1, a Y3, a Y2],[b Y2, b Y1, b Y3],[c Y3, c Y2, c Y1]]   (a,b,c = alpha,beta,gamma)
      Ynu = [[2 g1 Y1, (-g1+g2) Y3, (-g1-g2) Y2],
             [(-g1-g2) Y3, 2 g1 Y2, (-g1+g2) Y1],
             [(-g1+g2) Y2, (-g1-g2) Y1, 2 g1 Y3]]
      M_R = Lambda [[2Y1,-Y3,-Y2],[-Y3,2Y2,-Y1],[-Y2,-Y1,2Y3]]
 (52) m_nu = - Ynu^T M_R^{-1} Ynu <Hu>^2 ;  m_e = Ye <Hd>
 Text below (52): alpha,beta,gamma,g1 can be taken real, Lambda=1; m_nu depends on one complex g2/g1.
 Paper's benchmark (53)-(55): tau=0.008+0.98i, alpha/gamma=15.3, beta/gamma=0.054, g2/g1=0.029i
      -> r=0.0292, me/mmu=0.0048, mmu/mtau=0.0567, s12^2=0.459, s13^2=0.001, s23^2=0.749,
         dCP/pi=1.25, a21/pi=1.04, a31/pi=1.02, inverted ordering.
 Also implemented: Example 1 (Weinberg operator, flavon phiT=(u,0,0)): (36) me=diag(alpha,beta,gamma) u vd,
 (38) m_nu = [[2Y1,-Y3,-Y2],[-Y3,2Y2,-Y1],[-Y2,-Y1,2Y3]] vu^2 u^?/Lambda ; paper benchmark (39)-(41):
      tau=0.0111+0.9946i -> r=0.0292, s12^2=0.295, s13^2=0.0447, s23^2=0.651, dCP/pi=1.55 (2<->3 row perm.)
 NOTE: the task text said "Weinberg operator with g1,g2"; in the paper g1,g2 belong to the see-saw Example 3
 (50-52), the pure Weinberg operator (37-38) has no g1,g2 (and no free parameter besides scale).
"""
import sys, time
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from modular_a4 import Y_eta, rhoS, rhoT, W

# ---------------------------------------------------------------- mass matrices (batched over tau)
def _Ys(tau):
    tau = np.atleast_1d(np.asarray(tau, dtype=complex))
    return Y_eta(tau)  # (3,N)

def Ye_mat(tau, a, b, c):
    Y1, Y2, Y3 = _Ys(tau)
    M = np.zeros(Y1.shape + (3, 3), complex)
    M[..., 0, :] = a*np.stack([Y1, Y3, Y2], -1)
    M[..., 1, :] = b*np.stack([Y2, Y1, Y3], -1)
    M[..., 2, :] = c*np.stack([Y3, Y2, Y1], -1)
    return M

def Ynu_mat(tau, g1, g2):
    Y1, Y2, Y3 = _Ys(tau)
    M = np.zeros(Y1.shape + (3, 3), complex)
    p, m = -g1+g2, -g1-g2
    M[..., 0, :] = np.stack([2*g1*Y1, p*Y3, m*Y2], -1)
    M[..., 1, :] = np.stack([m*Y3, 2*g1*Y2, p*Y1], -1)
    M[..., 2, :] = np.stack([p*Y2, m*Y1, 2*g1*Y3], -1)
    return M

def MR_mat(tau, Lam=1.0):
    Y1, Y2, Y3 = _Ys(tau)
    M = np.zeros(Y1.shape + (3, 3), complex)
    M[..., 0, :] = np.stack([2*Y1, -Y3, -Y2], -1)
    M[..., 1, :] = np.stack([-Y3, 2*Y2, -Y1], -1)
    M[..., 2, :] = np.stack([-Y2, -Y1, 2*Y3], -1)
    return Lam*M

def M_e(tau, alpha, beta, gamma):
    """eq (51)-(52), <Hd>=1.  Convention: L_i appears as E^c_a (M_e)_{ai} L_i."""
    return Ye_mat(tau, alpha, beta, gamma)

def M_nu(tau, g1, g2, Lam=1.0):
    """eq (52): m_nu = -Ynu^T MR^-1 Ynu (<Hu>=1). Symmetric 3x3 in L basis."""
    Yn = Ynu_mat(tau, g1, g2)
    MR = MR_mat(tau, Lam)
    X = np.linalg.solve(MR, Yn)
    return -np.swapaxes(Yn, -1, -2) @ X

def M_nu_weinberg(tau, scale=1.0):
    """Example 1, eq (38): m_nu = MR-shaped matrix of Y times scale (= vu^2 u/Lambda)."""
    return scale*MR_mat(tau, 1.0)

# ---------------------------------------------------------------- observables
def _takagi(m):
    """m complex symmetric (...,3,3): returns masses ascending, U with U^T m U = diag(masses)."""
    H = np.conj(np.swapaxes(m, -1, -2)) @ m
    H = (H + np.conj(np.swapaxes(H, -1, -2)))/2
    w, U = np.linalg.eigh(H)
    d = np.einsum('...ji,...jk,...ki->...i', U, m, U)   # (U^T m U)_{ii}
    U = U*np.exp(-0.5j*np.angle(d))[..., None, :]
    return np.sqrt(np.maximum(w, 0)), U

def lepton_diag(Me):
    """Left rotation: Me^dag Me = U_L diag(m^2) U_L^dag (E^c M_e L convention). ascending masses (e,mu,tau)."""
    H = np.conj(np.swapaxes(Me, -1, -2)) @ Me
    H = (H + np.conj(np.swapaxes(H, -1, -2)))/2
    w, U = np.linalg.eigh(H)
    return np.sqrt(np.maximum(w, 0)), U

def pdg_extract(U):
    """PDG parametrisation: U = diag(phases) V(th12,th13,th23,delta) diag(1,e^{i a21/2},e^{i a31/2}).
    s13=|U13|, s12=|U12|/c13, s23=|U23|/c13; J=Im(U11 U22 U12* U21*)=c12 s12 c23 s23 c13^2 s13 sin d;
    cos d = (s23^2 s12^2 + c12^2 c23^2 s13^2 - |U31|^2)/(2 s12 c12 s23 c23 s13);
    a21/2 = arg(U11* U12); a31/2 = arg(U11* U13) + delta  (rephasing-invariant). Angles in rad, phases in [0,2pi)."""
    a = np.abs(U)
    s13 = a[..., 0, 2]; c13 = np.sqrt(1-s13**2)
    s12 = a[..., 0, 1]/c13; s23 = a[..., 1, 2]/c13
    c12 = np.sqrt(1-s12**2); c23 = np.sqrt(1-s23**2)
    J = np.imag(U[..., 0, 0]*U[..., 1, 1]*np.conj(U[..., 0, 1])*np.conj(U[..., 1, 0]))
    den = 2*s12*c12*s23*c23*s13
    cd = (s23**2*s12**2 + c12**2*c23**2*s13**2 - a[..., 2, 0]**2)/den
    cd = np.clip(cd, -1, 1)
    sd = J/(c12*s12*c23*s23*c13**2*s13)
    delta = np.mod(np.arctan2(sd, cd), 2*np.pi)
    a21 = np.mod(2*np.angle(np.conj(U[..., 0, 0])*U[..., 0, 1]), 2*np.pi)
    a31 = np.mod(2*(np.angle(np.conj(U[..., 0, 0])*U[..., 0, 2]) + delta), 2*np.pi)
    return dict(s12sq=s12**2, s13sq=s13**2, s23sq=s23**2, delta=delta, a21=a21, a31=a31, J=J)

def label_masses(m, U):
    """Paper's labelling: closest pair = (1,2) (m1<m2), isolated = 3.  |dm2atm| = |m3^2-(m1^2+m2^2)/2|,
    r = dm21^2/|dm2atm| (eq. Table 4 definition). Normal ordering iff m3 > m2 (i.e. isolated state heaviest)."""
    m = np.asarray(m); g01 = m[..., 1]-m[..., 0]; g12 = m[..., 2]-m[..., 1]
    iso_top = g12 > g01                      # isolated = heaviest -> order (0,1,2); else isolated = lightest -> (1,2,0)
    idx = np.where(iso_top[..., None], np.array([0, 1, 2]), np.array([1, 2, 0]))
    ms = np.take_along_axis(m, idx, -1)
    Us = np.take_along_axis(U, idx[..., None, :], -1)
    return ms, Us, iso_top

def observables(tau, alpha, beta, gamma, g1, g2, Lam=1.0, row_perm=None):
    me, UL = lepton_diag(M_e(tau, alpha, beta, gamma))
    mn, Un = _takagi(M_nu(tau, g1, g2, Lam))
    ms, Us, normal = label_masses(mn, Un)
    return _assemble(me, UL, ms, Us, normal, row_perm)

def _assemble(me, UL, ms, Us, normal, row_perm=None):
    U = np.conj(np.swapaxes(UL, -1, -2)) @ Us
    if row_perm is not None:
        U = U[..., row_perm, :]
    o = pdg_extract(U)
    d21 = ms[..., 1]**2-ms[..., 0]**2
    atm = np.abs(ms[..., 2]**2-(ms[..., 0]**2+ms[..., 1]**2)/2)
    o.update(U=U, m=ms, me=me, r=d21/atm, normal=normal, dm21=d21, dm31=ms[..., 2]**2-ms[..., 0]**2,
             me_mmu=me[..., 0]/me[..., 1], mmu_mtau=me[..., 1]/me[..., 2])
    return o

def observables_weinberg(tau, row_perm=None, alpha_beta_gamma=(1e-3, 1e-1, 1.0)):
    me = np.sort(np.array(alpha_beta_gamma))*np.ones(np.shape(tau)+(1,))
    UL = np.eye(3)*np.ones(np.shape(tau)+(1, 1))
    mn, Un = _takagi(M_nu_weinberg(np.atleast_1d(tau)))
    ms, Us, normal = label_masses(mn, Un)
    return _assemble(me, UL, ms, Us, normal, row_perm)

# ---------------------------------------------------------------- tests
def show(o, i=None):
    f = (lambda x: np.asarray(x).reshape(-1)[0])
    print(f"    r={f(o['r']):.4f} s12^2={f(o['s12sq']):.4f} s13^2={f(o['s13sq']):.4f} s23^2={f(o['s23sq']):.4f} "
          f"dCP/pi={f(o['delta'])/np.pi:.3f} a21/pi={f(o['a21'])/np.pi:.3f} a31/pi={f(o['a31'])/np.pi:.3f} "
          f"{'NO' if f(o['normal']) else 'IO'}  me/mmu={f(o['me_mmu']):.4f} mmu/mtau={f(o['mmu_mtau']):.4f}")

ALL = []
def rep(name, res, tol, extra=""):
    ok = bool(res < tol); ALL.append(ok)
    print(f"  {name}: {'PASS' if ok else 'FAIL'} residual={res:.3e} (tol {tol:g}) {extra}")

def physical(tau, p, which='nu'):
    """canonically normalised physical mass spectra: Kahler K=sum (-i tau+i taubar)^(-k)|psi|^2,
    k_E=k_N=k_L=1,k_H=0 => Me_phys = 2Im(tau)*Me ; Ynu_phys = 2Im(tau) Ynu, MR_phys = 2 Im(tau) MR."""
    f = 2*np.imag(tau)
    if which == 'e':
        return np.sqrt(np.linalg.eigvalsh((lambda M: M.conj().T@M)(f*M_e(tau, *p[:3])[0])))
    mn = f*M_nu(tau, p[3], p[4])[0]
    return np.sort(np.sqrt(np.linalg.eigvalsh(mn.conj().T@mn)))

def main():
    np.set_printoptions(precision=4, suppress=True, linewidth=160)
    p0 = (15.3, 0.054, 1.0, 1.0, 0.029j)  # alpha,beta,gamma,g1,g2 : paper (53)
    t0 = 0.008+0.98j
    print("=== Reproduce paper benchmarks ===")
    print("Example 3 (eq 53-55) tau=0.008+0.98i, a/c=15.3,b/c=0.054,g2/g1=0.029i; paper: r=.0292 me/mmu=.0048 mmu/mtau=.0567 "
          "s12=.459 s13=.001 s23=.749 d=1.25 a21=1.04 a31=1.02 IO")
    o = observables(np.array([t0]), *p0); show(o)
    print("   with 2<->3 row permutation:"); show(observables(np.array([t0]), *p0, row_perm=[0, 2, 1]))
    print("Example 1 Weinberg (eq 39-41) tau=0.0111+0.9946i; paper: r=.0292 s12=.295 s13=.0447 s23=.651 d=1.55 a21=.22 a31=1.80 IO (2<->3 perm)")
    tw = np.array([0.0111+0.9946j])
    show(observables_weinberg(tw)); print("   with 2<->3 row permutation:"); show(observables_weinberg(tw, row_perm=[0, 2, 1]))
    print("Seesaw point eq (45)-(46) as check of M_nu with g1=g2? (not specified; skipped)")

    print("\n=== (a) unitarity + modular invariance ===")
    U = o['U'][0]
    rep("PMNS unitarity |U U^dag - 1|", np.abs(U@U.conj().T-np.eye(3)).max(), 1e-12)
    # Takagi check
    mn = M_nu(np.array([t0]), p0[3], p0[4])[0]; ms, Un = _takagi(mn[None])
    rep("Takagi |U^T m U - D|", np.abs(Un[0].T@mn@Un[0]-np.diag(ms[0])).max()/ms[0].max(), 1e-10)
    rep("m_nu symmetric", np.abs(mn-mn.T).max()/np.abs(mn).max(), 1e-12)
    rng = np.random.default_rng(1)
    taus = [0.1+1.2j, -0.3+0.9j, 0.45+0.7j, 0.008+0.98j]
    pset = [(15.3, 0.054, 1.0, 1.0, 0.029j), (2.0, 0.3, 1.0, 1.0, 0.5+0.2j), (7.0, 0.1, 1.0, 0.8, -0.4+0.3j)]
    # T: tau->tau+1 with UNCHANGED parameters
    for nm, tf in (("T: tau->tau+1", lambda t: t+1), ("S: tau->-1/tau", lambda t: -1/t)):
        worst_e = worst_n = 0
        for t in taus:
            for p in pset:
                for w_, fn in (('e', 'e'), ('nu', 'nu')):
                    a = physical(t, p, fn); b = physical(tf(t), p, fn)
                    rr = np.abs(a-b).max()/np.abs(a).max()
                    if fn == 'e': worst_e = max(worst_e, rr)
                    else: worst_n = max(worst_n, rr)
        rep(nm+" charged-lepton spectrum (params unchanged, 2Im(tau) Kahler factor)", worst_e, 1e-9)
        rep(nm+" neutrino spectrum        (params unchanged, 2Im(tau) Kahler factor)", worst_n, 1e-9)
    # without Kahler factor S should fail (diagnostic)
    t = taus[0]; p = pset[1]
    a = np.linalg.svd(M_nu(t, p[3], p[4])[0], compute_uv=False); b = np.linalg.svd(M_nu(-1/t, p[3], p[4])[0], compute_uv=False)
    print(f"  (diagnostic) S without Kahler normalisation: nu spectrum rel. diff {np.abs(a-b).max()/a.max():.3e}; mass RATIOS diff "
          f"{np.abs(a/a.max()-b/b.max()).max():.2e}")
    # mixing-angle invariance under T,S (requires PMNS row ordering by mass: observable)
    worst = 0
    for t in taus:
        for p in pset:
            o1 = observables(np.array([t]), *p);
            for tf in (lambda x: x+1, lambda x: -1/x):
                o2 = observables(np.array([tf(t)]), *p)
                for k in ('s12sq', 's13sq', 's23sq', 'r'):
                    worst = max(worst, abs(o1[k][0]-o2[k][0]))
    rep("T,S invariance of r and mixing angles (unchanged params; U_e,U_nu rotate by same flavour rep)", worst, 1e-8)
    print("  => no parameter redefinition needed (paper states none): invariance holds with alpha,beta,gamma,g1,g2 FIXED,"
          " provided fields are canonically normalised (2 Im tau factors).")
    # phases invariance (delta, majorana) -- may legitimately shift under T,S? report
    dd = 0
    for t in taus:
        for p in pset:
            o1 = observables(np.array([t]), *p); o2 = observables(np.array([-1/t]), *p)
            d = lambda x, y: abs(np.angle(np.exp(1j*(x-y))))
            dd = max(dd, d(o1['delta'][0], o2['delta'][0]))
    print(f"  (info) max |delta_CP(tau)-delta_CP(-1/tau)| = {dd:.3e} rad (phases not required invariant: row/column rephasing + CP-like ambiguity)")

    print("\n=== (b) fixed points ===")
    for nm, t in (("tau=i", 1j), ("tau=exp(2pi i/3)", np.exp(2j*np.pi/3))):
        Y = Y_eta(np.array([t]))[:, 0]
        print(f" {nm}: Y/Y1 = {np.round(Y/Y[0], 5)}  (Y1={Y[0]:.5f}) |Y2^2+2Y1Y3|={abs(Y[1]**2+2*Y[0]*Y[2]):.1e}")
        if nm == "tau=i":
            print(f"    paper (32): Y1(1, 1-sqrt3, -2+sqrt3) = {np.round([1, 1-3**.5, -2+3**.5], 5)} ; "
                  f"|Y/Y1 - that|={np.abs(Y/Y[0]-np.array([1, 1-3**.5, -2+3**.5])).max():.1e}")
            rep("   Y(i) is eigenvector of rho(S) with eigenvalue -1 (paper (33))", np.abs(rhoS()@Y+Y).max(), 1e-10)
        else:
            ST = rhoS()@rhoT(); lam = (ST@Y)@np.conj(Y)/(Y@np.conj(Y))
            rep("   Y(w) eigenvector of rho(S)rho(T)", np.abs(ST@Y-lam*Y).max(), 1e-10, f"eigenvalue {lam:.4f}")
        MR = MR_mat(np.array([t]))[0]; mnu = M_nu_weinberg(np.array([t]))[0]
        for lab, M in (("M_R (=Weinberg m_nu shape)", MR),):
            s = np.linalg.svd(M, compute_uv=False)
            print(f"    {lab} singular values {s}, det={np.linalg.det(M):.3e}")
        # charged-lepton texture with alpha=beta=gamma=1 and seesaw
        Me = M_e(np.array([t]), 1, 1, 1)[0]; print(f"    Me(alpha=beta=gamma=1) sing. values {np.linalg.svd(Me, compute_uv=False)}")
        mn_ = M_nu(np.array([t]), 1.0, 0.3+0.2j)[0]
        print(f"    seesaw m_nu(g1=1,g2=.3+.2i) sing. values {np.linalg.svd(mn_, compute_uv=False)}")
        ow = observables_weinberg(np.array([t])); show(ow)
    print("    Paper statements: only (31),(32),(33): at tau=i Y is S-eigenvector (-1); no further texture/degeneracy statement"
          " found (Sec 3.1.2 notes best-fit tau close to i). Spectrum degeneracies above are my computation, not the paper's.")

    print("\n=== (c) parameter count (Example 3, eq 50-52) ===")
    print("  Lagrangian: alpha,beta,gamma,g1,g2,Lambda complex = 12 real, + tau = 2 real  -> 14 real.")
    # numerical rank of observable Jacobian
    def obs_vec(x):
        al, be, ga = x[0]+1j*x[1], x[2]+1j*x[3], x[4]+1j*x[5]
        g1, g2, La = x[6]+1j*x[7], x[8]+1j*x[9], x[10]+1j*x[11]
        t = np.array([x[12]+1j*x[13]])
        me, UL = lepton_diag(M_e(t, al, be, ga)); mn, Un = _takagi(M_nu(t, g1, g2, La))
        ms, Us, nrm = label_masses(mn, Un)
        U = np.conj(UL.swapaxes(-1, -2))@Us; q = pdg_extract(U)
        # absolute neutrino masses ordered; use log of masses (scale), angles, phases
        return np.array([*np.log(me[0]), *np.log(ms[0]), q['s12sq'][0], q['s13sq'][0], q['s23sq'][0],
                         np.cos(q['delta'][0]), np.sin(q['delta'][0]), np.cos(q['a21'][0]), np.sin(q['a21'][0]),
                         np.cos(q['a31'][0]), np.sin(q['a31'][0])])
    x0 = np.array([15.3, .3, .054, -.2, 1.0, .1, 1.0, .2, .1, .4, 1.3, -.5, 0.008, 0.98]) + 0.0
    h = 1e-6; Jac = np.stack([(obs_vec(x0+h*np.eye(14)[i])-obs_vec(x0-h*np.eye(14)[i]))/(2*h) for i in range(14)], 1)
    sv = np.linalg.svd(Jac, compute_uv=False)
    rank = int((sv > 1e-6*sv[0]).sum())
    print(f"  Jacobian (observables {Jac.shape[0]} x params 14) singular values: {sv}")
    rep("numerical rank == 8 (expected physical)", abs(rank-8), 0.5, f"rank={rank}")
    print("  Physical = 8 real: tau (2); alpha/gamma, beta/gamma (2) [Me spectrum -> me/mtau, mmu/mtau]; |g2/g1|, arg(g2/g1) (2);"
          " plus two overall scales (gamma*<Hd> = m_tau, g1^2<Hu>^2/|Lambda| = nu scale) (2).")
    print("  Unphysical 6 real: phases of alpha,beta,gamma (E_i^c rephasing), phases of g1 and Lambda (N^c / L rephasing; "
          "paper fn.7), and one modulus (|Lambda| degenerate with |g1|^2 scale; paper sets Lambda=1).")
    print("  Paper says: set Lambda=1 (its modulus is degenerate with g1^2 scale) and alpha,beta,gamma,g1 real -> remaining "
          "alpha/gamma, beta/gamma, g2/g1 (complex), tau + scales. Consistent with 8.")
    print("  Example 1 (Weinberg): alpha,beta,gamma,Lambda + tau: physical = 3 charged masses + 1 nu scale + 2 (tau) = 6 real;")
    print("    8 dimensionless nu quantities (3 mass ratios -> r, 3 angles, delta, 2 Majorana) all fixed by tau (paper).")

    print("\n=== (d) vectorised evaluation, 1e5 tau ===")
    N = 100000
    T = rng.uniform(-0.5, 0.5, N)+1j*rng.uniform(0.6, 2.0, N)
    _ = observables(T[:100], *p0)
    t1 = time.perf_counter(); ov = observables(T, *p0); dt = time.perf_counter()-t1
    print(f"  full observables (Me, seesaw m_nu, Takagi, PMNS, PDG phases) for {N} taus: {dt:.2f} s")
    sub = [0, 1, 2, 500, 99999]
    err = 0
    for i in sub:
        oi = observables(T[i:i+1], *p0)
        for k in ('s12sq', 's13sq', 's23sq', 'r'): err = max(err, abs(oi[k][0]-ov[k][i]))
    ur = np.abs(ov['U']@np.conj(np.swapaxes(ov['U'], -1, -2))-np.eye(3)).max()
    fin = np.isfinite(ov['r']).all() and np.isfinite(ov['delta']).all()
    rep("vectorised vs single-point agreement", err, 1e-9)
    rep("max PMNS unitarity residual over 1e5", ur, 1e-10, f"all finite={fin}")
    rep("speed < 30 s", dt, 30.0)
    # nondegeneracy caveat
    gaps = np.min(np.abs(np.diff(ov['m'], axis=-1)), -1)/ov['m'].max(-1)
    print(f"  (info) points with relative neutrino mass gap < 1e-6 (Takagi phase fix unreliable): {(gaps < 1e-6).sum()}")
    print("\nOVERALL:", "ALL PASS" if all(ALL) else "SOME FAIL", f"({sum(ALL)}/{len(ALL)})")

if __name__ == "__main__":
    main()
