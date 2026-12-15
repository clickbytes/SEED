"""gcp_basis.py — numerical generalised-CP real coupling subspace for census neutrino sectors (X = identity assumed; verified per model by residuals).
For basis tensors B_k(tau) (k=1..n) of the census invariant space, find complex A with conj(B_k(-conj tau)) = sum_j A_jk B_j(tau) for all tau (least squares over random taus; residual reported).
gCP (CP: tau -> -conj tau, L -> L*) requires M(tau;c) = conj(M(-conj tau; c)) i.e. c = A conj(c). If A conj(A) = 1 the fixed set is a REAL n-dim subspace; return a real basis V (n x n complex columns) with c = V t, t real.
Check: rho(S), rho(T) of the L irrep: X=identity is consistent iff conj(rho(T)) = rho(T)^-1 and rho(S) real-symmetric (reported).
"""
import numpy as np
def antilinear_map(model, ntau=8, seed=0):
    rng = np.random.default_rng(seed); ts = rng.uniform(-.45, .45, ntau)+1j*rng.uniform(.95, 2.0, ntau)
    n = model["n_nu"]; I = np.eye(n)
    B = np.stack([model["M_nu"](ts, I[k]) for k in range(n)], -1)                    # (N,3,3,n)
    Bm = np.stack([model["M_nu"](-ts.conj(), I[k]) for k in range(n)], -1).conj()   # conj(B(-conj tau))
    Am = B.reshape(-1, n); A, *_ = np.linalg.lstsq(Am, Bm.reshape(-1, n), rcond=None)
    resid = float(np.linalg.norm(Am@A-Bm.reshape(-1, n))/np.linalg.norm(Bm))
    return A, resid
def real_basis(A):
    """solve c = A conj(c): write c = x+iy, real linear system of size 2n."""
    n = A.shape[0]; Ar, Ai = A.real, A.imag
    # A conj(c) = (Ar+iAi)(x-iy) = (Ar x + Ai y) + i(Ai x - Ar y)
    Mbig = np.block([[Ar-np.eye(n), Ai], [Ai, -Ar-np.eye(n)]])
    u, s, vt = np.linalg.svd(Mbig); null = vt[np.sum(s > 1e-9):].T                 # (2n, d)
    V = null[:n]+1j*null[n:]
    return V, int(null.shape[1]), float(np.linalg.norm(A@A.conj()-np.eye(n)))


def find_X(model, nstart=25, seed=0):
    """CP matrix X on L (unitary) such that X^T conj(B(-conj tau)) X lies in span B. Returns X, residual. Identity tried first."""
    from scipy.linalg import expm
    from scipy.optimize import minimize
    rng = np.random.default_rng(seed); ts = rng.uniform(-.45, .45, 6)+1j*rng.uniform(.95, 2, 6); n = model["n_nu"]; I = np.eye(n)
    B = np.stack([model["M_nu"](ts, I[k]) for k in range(n)], -1).reshape(-1, n)
    Bc = [model["M_nu"](-ts.conj(), I[k]).conj() for k in range(n)]
    def res_X(X):
        Bm = np.stack([np.einsum('ji,njk,kl->nil', X, b, X) for b in Bc], -1).reshape(-1, n)
        A, *_ = np.linalg.lstsq(B, Bm, rcond=None); return float(np.linalg.norm(B@A-Bm)/np.linalg.norm(Bm)), A
    r0, A0 = res_X(np.eye(3))
    if r0 < 1e-9: return np.eye(3), r0
    def X_of(h):
        H = np.zeros((3, 3), complex); iu = np.triu_indices(3, 1)
        H[np.diag_indices(3)] = h[:3]; H[iu] = h[3:6]+1j*h[6:9]; H = H+np.triu(H, 1).conj().T; return expm(1j*H)
    f = lambda h: res_X(X_of(h))[0]
    best = min((minimize(f, rng.normal(0, 2, 9), method="BFGS", options=dict(gtol=1e-13, maxiter=4000)) for _ in range(nstart)), key=lambda r: r.fun)
    best = minimize(f, best.x, method="Nelder-Mead", options=dict(xatol=1e-14, fatol=1e-16, maxiter=20000))
    X = X_of(best.x); return X, res_X(X)[0]


def gcp_real_basis(model):
    """returns V (n x n complex, real span = gCP couplings), X, residual of the antilinear map, |A conj A - 1|."""
    X, rX = find_X(model)
    rng = np.random.default_rng(1); ts = rng.uniform(-.45, .45, 8)+1j*rng.uniform(.95, 2, 8); n = model["n_nu"]; I = np.eye(n)
    B = np.stack([model["M_nu"](ts, I[k]) for k in range(n)], -1).reshape(-1, n)
    Bm = np.stack([np.einsum('ji,njk,kl->nil', X, model["M_nu"](-ts.conj(), I[k]).conj(), X) for k in range(n)], -1).reshape(-1, n)
    A, *_ = np.linalg.lstsq(B, Bm, rcond=None); res = float(np.linalg.norm(B@A-Bm)/np.linalg.norm(Bm))
    V, d, inv = real_basis(A)
    return V, X, res, inv, d
