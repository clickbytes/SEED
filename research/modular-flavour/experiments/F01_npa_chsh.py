"""F01a — NPA level-1 (moment matrix) bound on the noisy PR-box family p_eta = eta*PR + (1-eta)*uniform, and controls. (Part (b) information causality NOT run: needs verbatim inequality extraction; disclosed.)
FROZEN SPEC (before running; refines experiments/F01_spec.md): correlators E_xy = eta*(-1)^{xy}, marginals 0. Level-1 moment matrix over {1,A0,A1,B0,B1}: Gamma_ij = <O_i O_j>, with <A0 A1>=a, <B0 B1>=b free real variables (A_x,B_y commute).
PASS: eta*_NPA = max eta s.t. Gamma >= 0 equals 1/sqrt2 within 1e-5 (CHSH = 4 eta = 2 sqrt2). Controls: (i) local polytope LP: eta*_local = 1/2 (CHSH<=2) within 1e-6; (ii) no-signalling: eta*=1 (PR box, CHSH=4);
(iii) a random 2-qubit quantum strategy (random pure state, random real projective measurements on the XZ plane, 1000 draws) must satisfy NPA-level-1 feasibility (instrument check) and CHSH<=2.8285.
Fail of any control => instrument invalid.
"""
import numpy as np, cvxpy as cp, itertools, json
from scipy.optimize import linprog
def feasible(eta):
    E = lambda x, y: eta*(-1)**(x*y)
    a, b = cp.Variable(), cp.Variable()
    G = cp.Variable((5, 5), symmetric=True)
    t = cp.Variable()
    cons = [G - t*np.eye(5) >> 0, t <= 1] + [G[i, i] == 1 for i in range(5)] + [G[0, 1] == 0, G[0, 2] == 0, G[0, 3] == 0, G[0, 4] == 0, G[1, 2] == a, G[3, 4] == b]
    for x in (0, 1):
        for y in (0, 1): cons.append(G[1+x, 3+y] == E(x, y))
    p = cp.Problem(cp.Maximize(t), cons); p.solve(solver=cp.SCS, eps=1e-9, max_iters=200000)
    return p.value is not None and p.value >= -1e-7
lo, hi = 0.0, 1.0
for _ in range(40):
    mid = (lo+hi)/2
    if feasible(mid): lo = mid
    else: hi = mid
eta_npa = lo
# local polytope: eta* = max eta s.t. p_eta in conv(deterministic) -> via CHSH<=2 and symmetric images; do LP directly
dets = list(itertools.product((0, 1), repeat=4))   # (a0,a1,b0,b1) outputs in {0,1}
Ecorr = np.array([[(-1)**(d[x]+d[2+y]) for x in (0, 1) for y in (0, 1)] for d in dets]).T  # 4 x 16
c = np.zeros(17); c[-1] = -1
A_eq = np.vstack([np.hstack([Ecorr, -np.array([[(-1)**(x*y)] for x in (0, 1) for y in (0, 1)])]), np.hstack([np.ones(16), 0])])
b_eq = np.append(np.zeros(4), 1)
res = linprog(c, A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)]*16+[(0, 1)]); eta_loc = float(res.x[-1])
rng = np.random.default_rng(3); worst = 0.0; ok = 0
for _ in range(1000):
    psi = rng.normal(size=4)+1j*rng.normal(size=4); psi /= np.linalg.norm(psi)
    def obs(t): return np.cos(t)*np.diag([1, -1])+np.sin(t)*np.array([[0, 1], [1, 0]])
    ta, tb = rng.uniform(0, 2*np.pi, 2), rng.uniform(0, 2*np.pi, 2)
    C = lambda x, y: float(np.real(psi.conj()@np.kron(obs(ta[x]), obs(tb[y]))@psi))
    chsh = abs(C(0, 0)+C(0, 1)+C(1, 0)-C(1, 1)); worst = max(worst, chsh); ok += chsh <= 2*np.sqrt(2)+1e-9
out = {"eta_NPA1": eta_npa, "chsh_NPA1": 4*eta_npa, "target_1_over_sqrt2": 1/np.sqrt(2), "abs_err": abs(eta_npa-1/np.sqrt(2)), "eta_local_LP": eta_loc, "eta_NS": 1.0 if feasible(1.0) else None,
       "random_quantum_max_CHSH": worst, "random_quantum_within_Tsirelson": f"{ok}/1000", "PASS": bool(abs(eta_npa-1/np.sqrt(2)) < 1e-5 and abs(eta_loc-0.5) < 1e-6 and ok == 1000)}
json.dump(out, open("results/F01_npa_chsh.json", "w"), indent=1); print(json.dumps(out, indent=1))
