"""G04 — spectral dimension of graph-generating rules. Does any simple rule that does NOT build the dimension in produce a finite d_s ~ 4?

FROZEN SPEC (before running)
Hypothesis H: dimension is an INPUT of graph-based generators, not an output. Test: positive control = random geometric graphs (RGG) on a periodic unit d-torus, d=2,3,4 (dimension
  put in by hand); expected plateau d_s ~ d. Rules without built-in dimension: Erdos-Renyi (mean degree 6), Barabasi-Albert (m=3), Watts-Strogatz (k=6, p=0.01 and p=0.1), random 6-regular.
Observable: d_s(sigma) = -2 dlnP/dlnsigma, P(sigma)= (1/N) sum_i exp(-sigma * mu_i), mu_i eigenvalues of the normalised graph Laplacian (random-walk), N=1500 nodes, 3 seeds.
Plateau definition (frozen): window sigma where P in [30/N, 0.2] (avoids t->0 lattice and finite-size saturation); report median and min/max of d_s over window.
Pass (positive control): |median d_s - d| <= 0.5 for d=2,3 and <= 0.9 for d=4 (finite-size bias grows with d). Hypothesis H supported if for every non-geometric rule median d_s is
  either > 8 (effectively infinite) or window empty/ unstable (max-min > 3) — i.e. no rule yields a stable plateau within 0.5 of 4 without tuning; Hypothesis H weakened if some rule gives a stable
  plateau in [3.5,4.5] with zero tuned parameters (WS small-world rings have d_s=1 at small sigma; checked).
Limitations: finite N; the only statement is about THIS rule list (no search over rules). Budget: 7 rule-instances x 3 seeds, dense eigh N=1500.
"""
import json
import numpy as np
from scipy.spatial import cKDTree
import networkx as nx

N = 1500

def lap_spectrum(A):
    d = A.sum(1); d[d == 0] = 1; Dm = 1/np.sqrt(d)
    L = np.eye(len(A)) - (Dm[:, None]*A*Dm[None, :])
    return np.linalg.eigvalsh(L)

def ds_curve(mu):
    sig = np.logspace(-1, 3.5, 400); P = np.exp(-np.outer(sig, mu)).mean(1)
    lnP = np.log(P); lns = np.log(sig); ds = -2*np.gradient(lnP, lns)
    return sig, P, ds

def window_stats(mu, N):
    sig, P, ds = ds_curve(mu); m = (P >= 30/N) & (P <= 0.2)
    if m.sum() < 8: return {"window_points": int(m.sum()), "median": None, "min": None, "max": None}
    v = ds[m]; return {"window_points": int(m.sum()), "median": float(np.median(v)), "min": float(v.min()), "max": float(v.max())}

def rgg(d, seed, mean_deg=14):
    rng = np.random.default_rng(seed); X = rng.uniform(0, 1, (N, d))
    from math import gamma, pi
    vol = pi**(d/2)/gamma(d/2+1); r = (mean_deg/(N*vol))**(1/d)
    t = cKDTree(X, boxsize=1.0); pairs = t.query_pairs(r, output_type="ndarray")
    A = np.zeros((N, N)); A[pairs[:, 0], pairs[:, 1]] = 1; A = A + A.T
    return A

def from_nx(G):
    G = nx.Graph(G); G = G.subgraph(max(nx.connected_components(G), key=len)).copy()
    return nx.to_numpy_array(G), G.number_of_nodes()

rules = {
  "RGG_d2": lambda s: rgg(2, s), "RGG_d3": lambda s: rgg(3, s), "RGG_d4": lambda s: rgg(4, s),
  "ER_k6": lambda s: from_nx(nx.gnp_random_graph(N, 6/N, seed=s))[0],
  "BA_m3": lambda s: from_nx(nx.barabasi_albert_graph(N, 3, seed=s))[0],
  "WS_k6_p0.01": lambda s: from_nx(nx.watts_strogatz_graph(N, 6, 0.01, seed=s))[0],
  "WS_k6_p0.1": lambda s: from_nx(nx.watts_strogatz_graph(N, 6, 0.1, seed=s))[0],
  "Regular6": lambda s: from_nx(nx.random_regular_graph(6, N, seed=s))[0],
}
if __name__ == "__main__":
    out = {"frozen_spec": __doc__, "results": {}}
    for name, f in rules.items():
        rows = []
        for seed in (1, 2, 3):
            A = f(seed); mu = lap_spectrum(A); rows.append(window_stats(mu, len(A)))
        meds = [r["median"] for r in rows if r["median"] is not None]
        out["results"][name] = {"per_seed": rows, "median_of_medians": float(np.median(meds)) if meds else None,
                                "span_max_min": float(max(r["max"] for r in rows if r["max"] is not None) - min(r["min"] for r in rows if r["min"] is not None)) if meds else None}
        print(name, out["results"][name]["median_of_medians"], out["results"][name]["span_max_min"], flush=True)
    R = out["results"]
    out["control_pass"] = bool(all(R[k]["median_of_medians"] is not None for k in ("RGG_d2", "RGG_d3", "RGG_d4")) and abs(R["RGG_d2"]["median_of_medians"]-2) <= .5 and abs(R["RGG_d3"]["median_of_medians"]-3) <= .5 and abs(R["RGG_d4"]["median_of_medians"]-4) <= .9)
    nongeo = [k for k in R if not k.startswith("RGG")]
    out["noninput_rules_with_plateau_3.5_4.5"] = [k for k in nongeo if R[k]["median_of_medians"] is not None and 3.5 <= R[k]["median_of_medians"] <= 4.5 and R[k]["span_max_min"] <= 3]
    out["H_dimension_is_input_supported"] = bool(out["control_pass"] and not out["noninput_rules_with_plateau_3.5_4.5"])
    json.dump(out, open("results/G04_spectral_dimension.json", "w"), indent=1)
    print({k: v for k, v in out.items() if k not in ("frozen_spec", "results")})
