"""Weight-2 modular forms of Gamma(4) ~ S4 (doublet 2 + triplet 3').
Source: J.T. Penedo, S.T. Petcov, arXiv:1806.11040v2 (read from the PDF; copied below).

--- Paper definitions (copied) ---
eta(z) = q^{1/24} prod_{k>=1}(1-q^k), q = e^{2 pi i z}                          (14)
{eta_i} = { eta(tau+1/2), eta(4 tau), eta(tau/4), eta((tau+1)/4), eta((tau+2)/4), eta((tau+3)/4) }  (16)
Y(a1..a6|tau) = d/dtau [ sum_i a_i log eta_i(tau) ]
   = a1 eta'(tau+1/2)/eta(tau+1/2) + 4 a2 eta'(4tau)/eta(4tau) + (a3/4) eta'(tau/4)/eta(tau/4)
     + a4 eta'((tau+1)/4)/eta((tau+1)/4) + a5 eta'((tau+2)/4)/eta((tau+2)/4)
     + a6 eta'((tau+3)/4)/eta((tau+3)/4),    sum_i a_i = 0                       (19)
 S: Y(a|-1/tau) = tau^2 Y(a5,a3,a2,a6,a1,a4|tau)                                (20)
 T: Y(a|tau+1)  = Y(a1,a2,a6,a3,a4,a5|tau)                                      (21)
 Y1 = Y(1,1,w,w^2,w,w^2|tau)           Y2 = Y(1,1,w^2,w,w^2,w|tau)
 Y3 = Y(1,-1,-1,-1,1,1|tau)
 Y4 = Y(1,-1,-w^2,-w,w^2,w|tau)        Y5 = Y(1,-1,-w,-w^2,w,w^2|tau)           (22), w=e^{2 pi i/3}
 doublet Y_2 = (Y1,Y2)^T ~ 2 ; triplet Y_3' = (Y3,Y4,Y5)^T ~ 3'                 (23)
 Transformation law (12): Y(gamma tau) = (c tau+d)^{2k} rho_Y(gamma) Y(tau), k=1 here.
--- Representation matrices (App. A.1, S^2=(ST)^3=T^4=1) ---
 2 : rho(S) = [[0,w],[w^2,0]],  rho(T) = [[0,1],[1,0]]                          (A.4)
 3 : rho(S) = 1/3 [[-1,2w^2,2w],[2w,2,-w^2],[2w^2,-w,2]],
     rho(T) = 1/3 [[-1,2w,2w^2],[2w,2w^2,-1],[2w^2,-1,2w]]                      (A.5)
 3': rho(S) = -(3-matrix S),  rho(T) = -(3-matrix T)                            (A.6)
--- q-expansions (App. B), y = i sqrt(q/3)  [as printed], z = e^{i pi/4}(q/4)^{1/4} ---
 -(8i/3pi) Y1 = 1-24y-72y^2+288y^3+216y^4+..       (B.1)
 -(8i/3pi) Y2 = 1+24y-72y^2-288y^3+216y^4+..       (B.2)
  (4i/pi)  Y3 = 1-8z+64z^3+32z^4+192z^5-512z^7+384z^8+..   (B.3)
  (2i/pi)(Y4+Y5) = 1+4z-32z^3+32z^4-96z^5+256z^7+384z^8+.. (B.4)
  (i/pi)(Y4-Y5) = 2 sqrt3 z (1+8z^2-24z^4-64z^6+..)        (B.5)
--- Constraints (C.2) ---
 (1/3)(Y3^2+2Y4Y5) = Y1Y2 ;  (1/3)(Y4^2+2Y3Y5) = Y2^2 ;  (1/3)(Y5^2+2Y3Y4) = Y1^2
 -(1/sqrt3)(Y3^2-Y4Y5) = Y1Y4-Y2Y5 ;  -(1/sqrt3)(Y5^2-Y3Y4) = Y1Y5-Y2Y3 ;
 -(1/sqrt3)(Y4^2-Y3Y5) = Y1Y3-Y2Y4
"""
import time, itertools
import numpy as np

W = np.exp(2j*np.pi/3)
_A = np.array([[1,1,W,W**2,W,W**2],
               [1,1,W**2,W,W**2,W],
               [1,-1,-1,-1,1,1],
               [1,-1,-W**2,-W,W**2,W],
               [1,-1,-W,-W**2,W,W**2]])
_CH = np.array([1,4,.25,.25,.25,.25])           # chain-rule factors d(arg)/dtau inverse: d/dtau log eta(c tau + s) = c * (eta'/eta)
_SH = np.array([.5,0,0,.25,.5,.75])
_MUL = np.array([1,4,.25,.25,.25,.25])

def _sigma1(N):
    s = np.zeros(N+1)
    for d in range(1, N+1): s[d::d] += d
    return s
_SIG = _sigma1(400)

def _nterms(x):
    m = np.min(x.imag)
    return int(min(400, np.ceil(40/(2*np.pi*m))+2))

def dlneta_E2(x):
    """Method 1: eta'/eta = (i pi/12) E2(x), E2 = 1-24 sum sigma1(n) q^n (vectorised)."""
    x = np.asarray(x, dtype=complex); N = _nterms(x)
    qn = np.exp(2j*np.pi*x)[..., None]**np.arange(1, N+1)
    return 1j*np.pi/12*(1 - 24*(qn*_SIG[1:N+1]).sum(-1))

def dlneta_lambert(x):
    """Method 2 (independent): log-derivative of the PRODUCT formula:
    eta'/eta = i pi/12 - 2 pi i sum_k k q^k/(1-q^k)  (Lambert series)."""
    x = np.asarray(x, dtype=complex); N = _nterms(x)
    q = np.exp(2j*np.pi*x)[..., None]; k = np.arange(1, N+1)
    qk = q**k
    return 1j*np.pi/12 - 2j*np.pi*(k*qk/(1-qk)).sum(-1)

def Y_forms(tau, dl=dlneta_E2):
    """Returns array (5, ...) = Y1..Y5 from eq (19),(22)."""
    tau = np.asarray(tau, dtype=complex)
    L = np.stack([_MUL[i]*dl(_arg(tau, i)) for i in range(6)])
    return np.einsum('ai,i...->a...', _A, L)

def _arg(tau, i):
    # arguments of eta_i: tau+1/2, 4tau, tau/4, (tau+1)/4, (tau+2)/4, (tau+3)/4
    return [tau+.5, 4*tau, tau/4, (tau+1)/4, (tau+2)/4, (tau+3)/4][i]

def Y_theta(tau, M=None):
    """Method 3 (independent of eta/E2): evaluate Y_i from the paper's App. B q-expansions
    extended by FITTING-FREE exact lattice identity is not available in the paper; so here the
    paper's printed truncated series are used. Valid only for small |q| (see tests)."""
    tau = np.asarray(tau, dtype=complex)
    q = np.exp(2j*np.pi*tau)
    y = 1j*np.sqrt(q/3); z = np.exp(1j*np.pi/4)*(q/4)**0.25
    Y1 = -3*np.pi/(8j)*(1-24*y-72*y**2+288*y**3+216*y**4)
    Y2 = -3*np.pi/(8j)*(1+24*y-72*y**2-288*y**3+216*y**4)
    Y3 = np.pi/(4j)*(1-8*z+64*z**3+32*z**4+192*z**5-512*z**7+384*z**8)
    S45 = np.pi/(2j)*(1+4*z-32*z**3+32*z**4-96*z**5+256*z**7+384*z**8)
    D45 = np.pi/(1j)*2*np.sqrt(3)*z*(1+8*z**2-24*z**4-64*z**6)
    return np.stack([Y1, Y2, Y3, (S45+D45)/2, (S45-D45)/2])

def rho2():
    return (np.array([[0,W],[W**2,0]]), np.array([[0,1],[1,0]]))
def rho3():
    S = np.array([[-1,2*W**2,2*W],[2*W,2,-W**2],[2*W**2,-W,2]])/3
    T = np.array([[-1,2*W,2*W**2],[2*W,2*W**2,-1],[2*W**2,-1,2*W]])/3
    return S, T
def rho3p():
    S, T = rho3(); return -S, -T

def main():
    allok = [True]
    def rep(name, res, tol):
        ok = bool(res < tol); allok[0] &= ok
        print(f"  {name}: {'PASS' if ok else 'FAIL'} residual={res:.3e} (tol {tol:g})")
    taus = [1j, np.exp(2j*np.pi/3), 0.1+1.2j, -0.3+0.9j, 0.45+0.7j]
    print("(a) E2-series (eq.19) vs Lambert-series of eta product (eq.14/19), all 5 forms")
    for t in taus:
        a = Y_forms(np.array([t]), dlneta_E2)[:, 0]; b = Y_forms(np.array([t]), dlneta_lambert)[:, 0]
        rep(f"tau={t:.4f}", np.abs(a-b).max()/np.abs(a).max(), 1e-10)
    print("(a') eta-definition vs paper's App. B truncated q-series (limited by truncation, small |q| only)")
    for t in [1j*1.2, 0.1+1.2j, 0.45+1.0j, 1j*0.9, 1j]:
        a = Y_forms(np.array([t]))[:, 0]; b = Y_theta(np.array([t]))[:, 0]
        r = np.abs(a-b).max()/np.abs(a).max()
        print(f"  tau={t:.3f} |q|={abs(np.exp(2j*np.pi*t)):.2e} rel dev={r:.3e}")
    t = 0.1+1.2j
    r = np.abs(Y_forms(np.array([t]))[:,0]-Y_theta(np.array([t]))[:,0]).max()/np.abs(Y_forms(np.array([t]))).max()
    rep("App.B series at tau=0.1+1.2i (truncation ~|z|^9 ~1e-6.. expected)", r, 1e-5)

    Yf = lambda x: Y_forms(np.array([x]))[:, 0]
    print("(b) covariance, paper's matrices: T: Y(tau+1)=rho(T)Y ; S: Y(-1/tau)=tau^2 rho(S)Y")
    S2, T2 = rho2(); S3, T3 = rho3p()
    for t in taus:
        Y = Yf(t); Ym = Yf(-1/t); Yp = Yf(t+1)
        n = np.abs(Y).max()
        rep(f"doublet T {t:.3f}", np.abs(Yp[:2]-T2@Y[:2]).max()/n, 1e-10)
        rep(f"doublet S {t:.3f}", np.abs(Ym[:2]-t**2*S2@Y[:2]).max()/(abs(t)**2*n), 1e-10)
        rep(f"triplet3' T {t:.3f}", np.abs(Yp[2:]-T3@Y[2:]).max()/n, 1e-10)
        rep(f"triplet3' S {t:.3f}", np.abs(Ym[2:]-t**2*S3@Y[2:]).max()/(abs(t)**2*n), 1e-10)
    print("  convention scan at tau=0.1+1.2i (matrix, transpose, conj, inverse, sign):")
    t = 0.1+1.2j; Y = Yf(t); Ym = Yf(-1/t); Yp = Yf(t+1)
    for name, (S, T), sl in [("2", rho2(), slice(0,2)), ("3'", rho3p(), slice(2,5)), ("3 (rep of Y3..5?)", rho3(), slice(2,5))]:
        for cname, f in [("as paper", lambda M: M), ("transpose", lambda M: M.T), ("conj", lambda M: M.conj()),
                         ("inverse", lambda M: np.linalg.inv(M)), ("-M", lambda M: -M)]:
            rT = np.abs(Yp[sl]-f(T)@Y[sl]).max()/np.abs(Y).max()
            rS = np.abs(Ym[sl]-t**2*f(S)@Y[sl]).max()/np.abs(t**2*Y).max()
            print(f"    rep {name:18s} {cname:10s}: T res {rT:.2e}  S res {rS:.2e}")
    print("(c) algebraic constraints (C.2) with Y3..Y5 EXACTLY as eq.(22): residual relative to |Y|^2")
    rng = np.random.default_rng(1)
    T = np.concatenate([np.array(taus), rng.uniform(-.5,.5,1000)+1j*rng.uniform(.6,2,1000)])
    Yall = Y_forms(T); s3 = np.sqrt(3)
    def rels(Y1,Y2,Y3,Y4,Y5):
        return {"(Y3^2+2Y4Y5)/3 - Y1Y2": (Y3**2+2*Y4*Y5)/3 - Y1*Y2,
            "(Y4^2+2Y3Y5)/3 - Y2^2": (Y4**2+2*Y3*Y5)/3 - Y2**2,
            "(Y5^2+2Y3Y4)/3 - Y1^2": (Y5**2+2*Y3*Y4)/3 - Y1**2,
            "-(Y3^2-Y4Y5)/sqrt3 - (Y1Y4-Y2Y5)": -(Y3**2-Y4*Y5)/s3 - (Y1*Y4-Y2*Y5),
            "-(Y5^2-Y3Y4)/sqrt3 - (Y1Y5-Y2Y3)": -(Y5**2-Y3*Y4)/s3 - (Y1*Y5-Y2*Y3),
            "-(Y4^2-Y3Y5)/sqrt3 - (Y1Y3-Y2Y4)": -(Y4**2-Y3*Y5)/s3 - (Y1*Y3-Y2*Y4)}
    sc = np.abs(Yall).max(0)**2
    for k, v in rels(*Yall).items(): rep(k, (np.abs(v)/sc).max(), 1e-10)
    # Diagnosis: ratio lhs/rhs is constant (4/9 for the first three, -2/3 for the last three), i.e. the paper's
    # (C.2) holds iff the triplet is rescaled Y3..5 -> kappa*Y3..5 with kappa^2*(4/9)... => kappa = -3/2.
    kap = -1.5
    Ys = np.concatenate([Yall[:2], kap*Yall[2:]])
    print(f"  Same relations with triplet rescaled by kappa={kap} (found by ratio analysis: ratios 4/9 and -2/3 are constant):")
    for k, v in rels(*Ys).items(): rep(k, (np.abs(v)/sc).max(), 1e-10)
    print("(d) timing, 1e5 points (all 5 forms, 6 log-derivatives each)")
    P = rng.uniform(-.5,.5,100000) + 1j*rng.uniform(.6,2.0,100000)
    t0 = time.perf_counter(); Yv = Y_forms(P); dt = time.perf_counter()-t0
    print(f"  E2 method: {dt:.2f} s for 1e5 points; constraint max res (kappa-rescaled) {np.abs((2.25*(Yv[2]**2+2*Yv[3]*Yv[4]))/3-Yv[0]*Yv[1]).max()/np.abs(Yv).max()**2:.2e}")
    print("OVERALL:", "ALL PASS" if allok[0] else "SOME FAIL (see above)")

if __name__ == "__main__":
    main()
