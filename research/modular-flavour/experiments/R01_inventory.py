"""R01 — Independent parameter inventory with ACTUAL RANK of dependencies.

FROZEN SPEC (written before running)
Hypothesis: naive symbol counts overstate (or mis-state) independent physical parameters;
  the true count = dimension of physical parameter space = (#Lagrangian params) - (#broken
  unitary-symmetry generators acting on them). Expected textbook numbers:
  quark Yukawa sector 10 (6 m + 3 angles + 1 CP); lepton sector with Majorana nu: 12
  (3+3 masses, 3 angles, 1 Dirac + 2 Majorana phases).
Inputs: field content (3 gens of Q,u,d,L,e; no nuc, nu mass via Weinberg operator kappa);
  group SU(3)xSU(2)xU(1); renormalisable Lagrangian + dim-5 Weinberg operator.
Assumptions: generic (random) Yukawa matrices; rank computed numerically at a random point
  (generic rank = max rank); tolerance via singular-value gap.
Baseline: textbook counts above (19 SM, 28 with Majorana neutrino masses).
Controls: (i) rank must be stable across several random points and seeds; (ii) singular-value
  gap must be clear (>1e-6 relative); (iii) a deliberately non-generic point (Y=identity)
  must give a SMALLER rank (instrument sensitivity).
Pass: computed physical-parameter counts equal the textbook baseline. Fail: any mismatch.
Search budget: none (linear algebra). Stop: after quark, lepton, and electroweak tree-level checks.

Also: tree-level electroweak relations — rank of the Jacobian of (e, G_F-like v, m_W, m_Z, sin2thW,
alpha) w.r.t. (g, g', v): expected 3 independent among 6 observables.
"""
import json
import numpy as np
import sympy as sp

rng_seeds = [1, 2, 3, 4, 5]
N = 3


def herm_basis(n):
    """Real basis of n x n Hermitian matrices (n^2 elements)."""
    B = []
    for i in range(n):
        E = np.zeros((n, n), complex); E[i, i] = 1; B.append(E)
    for i in range(n):
        for j in range(i + 1, n):
            E = np.zeros((n, n), complex); E[i, j] = E[j, i] = 1; B.append(E)
            E = np.zeros((n, n), complex); E[i, j] = 1j; E[j, i] = -1j; B.append(E)
    return B


def vec(*mats):
    out = []
    for M in mats:
        out += list(M.real.ravel()) + list(M.imag.ravel())
    return np.array(out)


def rank_of(cols, tol=1e-9):
    A = np.array(cols).T
    s = np.linalg.svd(A, compute_uv=False)
    r = int((s > tol * s[0]).sum())
    gap = (s[r - 1] / (s[r] if r < len(s) else np.nan)) if r < len(s) else None
    return r, s, gap


def rand_c(rng, shape, sym=False):
    M = rng.normal(size=shape) + 1j * rng.normal(size=shape)
    return (M + M.T) / 2 if sym else M


def quark(seed, degenerate=False):
    rng = np.random.default_rng(seed)
    Yu = np.eye(N, dtype=complex) if degenerate else rand_c(rng, (N, N))
    Yd = np.eye(N, dtype=complex) if degenerate else rand_c(rng, (N, N))
    H = herm_basis(N)
    cols = []
    # generators: U(3)_Q (acts on left of both), U(3)_u (right of Yu), U(3)_d (right of Yd)
    for h in H:
        cols.append(vec(1j * h @ Yu, 1j * h @ Yd))            # Q rotation
    for h in H:
        cols.append(vec(-1j * Yu @ h, 0 * Yd))                 # u rotation
    for h in H:
        cols.append(vec(0 * Yu, -1j * Yd @ h))                 # d rotation
    r, s, gap = rank_of(cols)
    ntot = 2 * 2 * N * N                                       # Yu,Yd complex -> 36 real
    return {"n_params": ntot, "n_generators": len(cols), "orbit_rank": r,
            "unbroken_generators": len(cols) - r, "physical_params": ntot - r, "gap": None if gap is None else float(gap)}


def lepton(seed, majorana=True, degenerate=False):
    rng = np.random.default_rng(seed)
    Ye = np.eye(N, dtype=complex) if degenerate else rand_c(rng, (N, N))
    K = np.eye(N, dtype=complex) if degenerate else rand_c(rng, (N, N), sym=True)
    H = herm_basis(N)
    cols = []
    for h in H:   # L rotation: Ye -> U Ye ; kappa -> U kappa U^T
        d_ye = 1j * h @ Ye
        d_k = 1j * (h @ K + K @ h.T)
        cols.append(vec(d_ye, d_k) if majorana else vec(d_ye))
    for h in H:   # e rotation
        d_ye = -1j * Ye @ h
        cols.append(vec(d_ye, 0 * K) if majorana else vec(d_ye))
    r, s, gap = rank_of(cols)
    ntot = 2 * N * N + (2 * N * (N + 1) // 2 if majorana else 0)
    return {"n_params": ntot, "n_generators": len(cols), "orbit_rank": r,
            "unbroken_generators": len(cols) - r, "physical_params": ntot - r, "gap": None if gap is None else float(gap)}


def electroweak():
    g, gp, v = sp.symbols("g gp v", positive=True)
    obs = {
        "e": g * gp / sp.sqrt(g**2 + gp**2),
        "alpha": (g * gp / sp.sqrt(g**2 + gp**2))**2 / (4 * sp.pi),
        "sin2thW": gp**2 / (g**2 + gp**2),
        "mW": g * v / 2,
        "mZ": v * sp.sqrt(g**2 + gp**2) / 2,
        "GF": 1 / (sp.sqrt(2) * v**2),
    }
    J = sp.Matrix([[sp.diff(f, x) for x in (g, gp, v)] for f in obs.values()])
    pt = {g: 0.65, gp: 0.36, v: 246.0}
    Jn = np.array(J.subs(pt).evalf().tolist(), dtype=float)
    # scale columns/rows to log-derivatives so units do not distort the rank
    vals = np.array([float(f.subs(pt)) for f in obs.values()])
    xs = np.array([pt[g], pt[gp], pt[v]])
    L = Jn * xs[None, :] / vals[:, None]
    return {"observables": list(obs), "n_obs": len(obs), "n_lagr_params": 3,
            "log_jacobian_rank": int(np.linalg.matrix_rank(L, tol=1e-9)),
            "note": "6 observables determined by 3 Lagrangian params: 3 tree-level relations. "
                    "Loop corrections + conventions change the practical count; not modelled here."}


if __name__ == "__main__":
    out = {"frozen_spec": __doc__}
    out["quark_generic"] = [quark(s) for s in rng_seeds]
    out["quark_degenerate_control"] = quark(0, degenerate=True)
    out["lepton_majorana_generic"] = [lepton(s) for s in rng_seeds]
    out["lepton_dirac_nuless_generic"] = [lepton(s, majorana=False) for s in rng_seeds]
    out["lepton_degenerate_control"] = lepton(0, degenerate=True)
    out["electroweak_tree"] = electroweak()

    # verdict against frozen baseline
    q = {r["physical_params"] for r in out["quark_generic"]}
    l = {r["physical_params"] for r in out["lepton_majorana_generic"]}
    l0 = {r["physical_params"] for r in out["lepton_dirac_nuless_generic"]}
    out["verdict"] = {
        "quark_physical_params": sorted(q), "quark_expected": 10,
        "lepton_majorana_physical_params": sorted(l), "lepton_expected": 12,
        "lepton_no_nu_mass_physical_params": sorted(l0), "lepton_no_nu_expected": 3,
        "controls_smaller_rank": (out["quark_degenerate_control"]["orbit_rank"] < out["quark_generic"][0]["orbit_rank"]),
    }
    # non-flavour SM inputs, declared by hand (no numerical values loaded: values must be sourced/verified in later work)
    out["bookkeeping_count"] = {
        "gauge couplings g1,g2,g3": 3,
        "quark + charged-lepton masses (from Yukawa sector minus CKM)": 9,
        "CKM angles+phase": 4,
        "Higgs vev + quartic (v, lambda / m_H)": 2,
        "theta_QCD": 1,
        "SM total": 19,
        "neutrino masses": 3, "PMNS angles": 3, "Dirac phase": 1, "Majorana phases": 2,
        "SM + Majorana neutrinos": 28,
        "cosmological extras (model-dependent; prompt says 33 total => 5)": 5,
    }
    json.dump(out, open("results/R01_inventory.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "frozen_spec"}, indent=1))
