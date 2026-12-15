"""Weight-2 modular forms of Gamma(3) (A4 triplet, Feruglio arXiv:1706.08749)."""
import time, itertools
import numpy as np

W = np.exp(2j*np.pi/3)

def _sigma1(N):
    s = np.zeros(N+1)
    for d in range(1, N+1):
        s[d::d] += d
    return s

_SIG = _sigma1(200)

def dlneta(x, N=None):
    """eta'(x)/eta(x) = (i pi/12) E2(x), E2 = 1 - 24 sum sigma1(n) q^n; vectorised."""
    x = np.asarray(x, dtype=complex)
    if N is None:
        m = np.min(x.imag)
        N = int(min(200, np.ceil(40/(2*np.pi*m))+2))  # |q|^N < ~1e-17
    q = np.exp(2j*np.pi*x)
    n = np.arange(1, N+1)
    qn = q[..., None]**n
    E2 = 1 - 24*(qn*_SIG[1:N+1]).sum(-1)
    return 1j*np.pi/12*E2

def Y_eta(tau):
    tau = np.asarray(tau, dtype=complex)
    a0 = dlneta(tau/3); a1 = dlneta((tau+1)/3); a2 = dlneta((tau+2)/3); b = dlneta(3*tau)
    Y1 = 1j/(2*np.pi)*(a0 + a1 + a2 - 27*b)
    # NOTE: the task text had eta'(3tau)/eta(3tau) as first term of Y2,Y3; numerically that FAILS
    # (not matching q-expansion). Feruglio's actual formula has eta'(tau/3)/eta(tau/3) there.
    Y2 = -1j/np.pi*(a0 + W**2*a1 + W*a2)
    Y3 = -1j/np.pi*(a0 + W*a1 + W**2*a2)
    return np.stack([Y1, Y2, Y3])

def Y_q(tau, M=16):
    """Independent: Y1=a^2, Y2=-2ac, Y3=-2c^2 (Borwein cubic thetas, lattice sums;
    reproduces 1+12q+36q^2+12q^3.., -6q^(1/3)(1+7q+8q^2..), -18q^(2/3)(1+2q+5q^2..))."""
    tau = np.asarray(tau, dtype=complex)
    m, n = np.meshgrid(np.arange(-M, M+1), np.arange(-M, M+1), indexing='ij')
    Ea = (m*m + m*n + n*n).ravel().astype(float)
    mf, nf = m.ravel()+1/3, n.ravel()+1/3
    Ec = mf*mf + mf*nf + nf*nf
    t = tau[..., None]
    a = np.exp(2j*np.pi*t*Ea).sum(-1)
    c = np.exp(2j*np.pi*t*Ec).sum(-1)
    return np.stack([a*a, -2*a*c, -2*c*c])

def rhoS(): return np.array([[-1,2,2],[2,-1,2],[2,2,-1]])/3
def rhoT(conj=False): return np.diag([1, W**2, W] if conj else [1, W, W**2])

def main():
    taus = [1j, np.exp(2j*np.pi/3), 0.1+1.2j, -0.3+0.9j, 0.45+0.7j]
    allok = True
    def rep(name, res, tol, ok=None):
        nonlocal allok
        ok = (res < tol) if ok is None else ok
        allok &= bool(ok)
        print(f"  {name}: {'PASS' if ok else 'FAIL'} residual={res:.3e}")
    print("(1) eta-based vs lattice/q-expansion (|q|<0.2 required)")
    for t in taus:
        q = abs(np.exp(2j*np.pi*t))
        d = np.abs(Y_eta(np.array([t]))[:,0]-Y_q(np.array([t]))[:,0]).max()
        rep(f"tau={t:.4f} |q|={q:.3f}", d, 1e-10)
    # explicit truncated series check at tau=i
    t = 1j; q = np.exp(2j*np.pi*t)
    s1 = 1+12*q+36*q**2+12*q**3+12*q**4+72*q**5
    s2 = -6*q**(1/3)*(1+7*q+8*q**2); s3 = -18*q**(2/3)*(1+2*q+5*q**2)
    e = Y_eta(np.array([t]))[:,0]
    print(f"  truncated series at tau=i vs eta: {abs(e[0]-s1):.2e} {abs(e[1]-s2):.2e} {abs(e[2]-s3):.2e} (limited by truncation)")
    print("(2) constraint Y2^2+2 Y1 Y3 = 0")
    for t in taus:
        Y = Y_eta(np.array([t]))[:,0]
        r = abs(Y[1]**2+2*Y[0]*Y[2]); rep(f"tau={t:.4f}", r/np.abs(Y).max()**2, 1e-12)
    print("(3) covariance: Y(tau+1)=rhoT Y, Y(-1/tau)=tau^2 rhoS Y")
    for t in taus:
        Y = lambda x: Y_eta(np.array([x]))[:,0]
        rT = np.abs(Y(t+1)-rhoT()@Y(t)).max()/np.abs(Y(t)).max()
        rS = np.abs(Y(-1/t)-t**2*rhoS()@Y(t)).max()/np.abs(t**2*Y(t)).max()
        rep(f"T tau={t:.4f}", rT, 1e-10); rep(f"S tau={t:.4f}", rS, 1e-10)
    print("  convention scan (diag/perm variants) at tau=0.1+1.2i:")
    t = 0.1+1.2j; Y = lambda x: Y_eta(np.array([x]))[:,0]
    for conj in (False, True):
        r = np.abs(Y(t+1)-rhoT(conj)@Y(t)).max()
        print(f"    T with {'diag(1,w^2,w)' if conj else 'diag(1,w,w^2)'}: {r:.2e}")
    for sg in (1,-1):
        r = np.abs(Y(-1/t)-sg*t**2*rhoS()@Y(t)).max()
        print(f"    S sign {sg:+d}: {r:.2e}")
    print("(4) performance, 1e5 points")
    rng = np.random.default_rng(0)
    T = rng.uniform(-0.5,0.5,100000) + 1j*rng.uniform(0.6,2.0,100000)
    t0 = time.perf_counter(); Yv = Y_eta(T); dt = time.perf_counter()-t0
    ref = Y_q(T[:50])
    err = np.abs(Yv[:,:50]-ref).max()
    cons = np.abs(Yv[1]**2+2*Yv[0]*Yv[2]).max()
    print(f"  eta version: {dt:.3f} s for 1e5 points; max dev vs lattice (50 pts) {err:.2e}; max constraint residual {cons:.2e}")
    rep("perf+accuracy", max(err, cons), 1e-9)
    print("OVERALL:", "ALL PASS" if allok else "SOME FAIL")

if __name__ == "__main__":
    main()
