"""G04 v2 — spectral dimension, larger N via Hutchinson trace estimator. See G04_spectral_dimension.py for v1.
# G04 v2b: v2 was too slow (no rule finished in 3.7 min; est. 50 min). Reduced to N=8000, 8 probes, 50 sigma points, 1 seed; ALL pass/fail criteria of v2 unchanged. v2 produced no results.
DISCLOSURE: v1 (N=1500, window P in [30/N,0.2]) FAILED its frozen positive control (RGG d2 gave 2.99, d3 gave 3.57; criteria |d_s-d|<=0.5), so v1 results are INVALID for conclusions.
The v1 output for non-geometric rules had already been SEEN by the coordinator (ER 3.85, BA 3.99, 6-regular 3.88 with span ~2.6) before writing v2: this contaminates the choice of v2 and is declared.
FROZEN v2 (before running v2): N=20000; P(sigma) = tr exp(-sigma L)/N estimated with 24 Rademacher probes (expm_multiply on the sparse random-walk normalised Laplacian),
window P in [100/N, 0.05] (i.e. [0.005,0.05]); d_s = -2 dlnP/dlnsigma. Controls RGG d=2,3,4 (mean degree 14): pass if |median d_s - d| <= 0.4 for d=2,3 and <= 0.7 for d=4.
Non-geometric rules (same list as v1). Hypothesis H (dimension is an INPUT): supported if the controls pass and no non-geometric rule gives a median in [3.5,4.5] with (max-min) within window <= 1.0
(a genuine plateau must be flat: threshold TIGHTENED from v1's 3 to 1.0 because v1's was too loose). Hypothesis weakened otherwise. If controls fail again: no conclusion (instrument invalid).
Seeds: 2 per rule. Budget: ~15 min CPU.
"""
import json
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.spatial import cKDTree
import networkx as nx
from math import gamma, pi

N = 8000

def rgg_edges(d, seed, mean_deg=14):
    rng = np.random.default_rng(seed); X = rng.uniform(0, 1, (N, d))
    vol = pi**(d/2)/gamma(d/2+1); r = (mean_deg/(N*vol))**(1/d)
    t = cKDTree(X, boxsize=1.0); pr = t.query_pairs(r, output_type="ndarray")
    return pr

def sparse_from_edges(pr, n):
    A = sp.coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(n, n)); A = (A + A.T).tocsr(); A.data[:] = 1; return A

def nxA(G):
    G = nx.Graph(G); G = G.subgraph(max(nx.connected_components(G), key=len)).copy()
    return nx.to_scipy_sparse_array(G, format="csr").astype(float), G.number_of_nodes()

def Lrw(A):
    d = np.asarray(A.sum(1)).ravel(); d[d == 0] = 1; Dm = sp.diags(1/np.sqrt(d))
    return sp.identity(A.shape[0]) - Dm @ A @ Dm

def curve(L, probes=8, seed=0):
    n = L.shape[0]; rng = np.random.default_rng(seed); sig = np.logspace(-0.3, 3.0, 50)
    P = np.zeros_like(sig)
    for _ in range(probes):
        z = rng.choice([-1.0, 1.0], n)
        # integrate stepwise over the log grid via repeated expm_multiply
        v = z.copy(); s_prev = 0.0
        for k, s in enumerate(sig):
            v = expm_multiply(-(s - s_prev)*L, v); s_prev = s
            P[k] += z @ v/n
    P /= probes; ds = -2*np.gradient(np.log(P), np.log(sig)); return sig, P, ds

def stats(L):
    n = L.shape[0]; sig, P, ds = curve(L); m = (P >= 100/n) & (P <= 0.05)
    if m.sum() < 5: return {"window_points": int(m.sum()), "median": None}
    v = ds[m]; return {"window_points": int(m.sum()), "median": float(np.median(v)), "min": float(v.min()), "max": float(v.max())}

rules = {
  "RGG_d2": lambda s: Lrw(sparse_from_edges(rgg_edges(2, s), N)), "RGG_d3": lambda s: Lrw(sparse_from_edges(rgg_edges(3, s), N)),
  "RGG_d4": lambda s: Lrw(sparse_from_edges(rgg_edges(4, s), N)),
  "ER_k6": lambda s: Lrw(nxA(nx.fast_gnp_random_graph(N, 6/N, seed=s))[0]),
  "BA_m3": lambda s: Lrw(nxA(nx.barabasi_albert_graph(N, 3, seed=s))[0]),
  "WS_k6_p0.01": lambda s: Lrw(nxA(nx.watts_strogatz_graph(N, 6, 0.01, seed=s))[0]),
  "Regular6": lambda s: Lrw(nxA(nx.random_regular_graph(6, N, seed=s))[0]),
}
if __name__ == "__main__":
    out = {"frozen_spec": __doc__, "results": {}}
    for name, f in rules.items():
        rows = [stats(f(s)) for s in (1,)]
        meds = [r["median"] for r in rows if r["median"] is not None]
        out["results"][name] = {"per_seed": rows, "median_of_medians": float(np.median(meds)) if meds else None,
                                "span": float(max(r["max"] for r in rows if r.get("max") is not None) - min(r["min"] for r in rows if r.get("min") is not None)) if meds else None}
        print(name, out["results"][name]["median_of_medians"], out["results"][name]["span"], flush=True)
    R = out["results"]
    ok = all(R[k]["median_of_medians"] is not None for k in ("RGG_d2", "RGG_d3", "RGG_d4"))
    out["control_pass"] = bool(ok and abs(R["RGG_d2"]["median_of_medians"]-2) <= .4 and abs(R["RGG_d3"]["median_of_medians"]-3) <= .4 and abs(R["RGG_d4"]["median_of_medians"]-4) <= .7)
    ng = [k for k in R if not k.startswith("RGG")]
    out["noninput_rules_with_flat_plateau_3.5_4.5"] = [k for k in ng if R[k]["median_of_medians"] is not None and 3.5 <= R[k]["median_of_medians"] <= 4.5 and R[k]["span"] <= 1.0]
    out["H_dimension_is_input_supported"] = bool(out["control_pass"] and not out["noninput_rules_with_flat_plateau_3.5_4.5"])
    json.dump(out, open("results/G04v2b_spectral_dimension.json", "w"), indent=1)
    print({k: v for k, v in out.items() if k not in ("frozen_spec", "results")})
