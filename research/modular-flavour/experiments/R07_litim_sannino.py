"""R07a — Litim-Sannino gauge-Yukawa model: positive control for UV coupling reduction.

FROZEN SPEC (written before running)
Hypothesis: in the (alpha_g, alpha_y) subsystem of the Litim-Sannino model (SU(Nc) with Nf Dirac
  fermions + Nf x Nf scalar), the interacting UV fixed point exists for small epsilon = Nf/Nc - 11/3 > 0
  and has exactly ONE UV-relevant direction in the 2-coupling subsystem?? (to be MEASURED: count of
  negative stability-matrix eigenvalues; convention beta = d alpha / d ln mu, negative eigenvalue =
  UV-attractive = relevant). Expected from literature: alpha_g* = 0.4561 eps + 0.7808 eps^2 (NLO),
  alpha_y* = 0.2105 eps + ... Reduction claim: a 2-d coupling space -> a lower-dim UV critical surface.
Inputs (all declared): gauge group SU(Nc), Nf, the structural parameter epsilon, Yukawa/gauge structure.
  epsilon is an INPUT, so this does NOT derive anything about our universe.
Assumptions: beta functions as below (NLO gauge, LO Yukawa) as recalled from arXiv:1406.2337 sec.2;
  they are NOT yet verified against the paper text (provenance check pending -> maturity capped at 1-2).
  Verification used here: the LO fixed point reproduces the independently remembered numbers 0.4561, 0.2105
  (a weak internal consistency check, not a source check).
  alpha_h (quartic) subsystem deliberately EXCLUDED: its beta function coefficients are not reliably
  known to me (would need the source). Hence claim restricted to the (g,y) subsystem.
Baseline: perturbative one-loop counting (no interacting fixed point for Nf/Nc<11/3 ... asymptotic freedom lost).
Controls: (i) eps<0 (Nf/Nc<11/3): no positive FP expected; (ii) finite-difference Jacobian vs analytic
  Jacobian must agree; (iii) fixed-point eigenvalues scale ~ eps^2 for small eps (known scaling of theta).
Pass: positive real FP found for eps>0; eigenvalues real; control (i) has no FP in the positive quadrant;
  (ii) agreement <1e-6; counts of negative eigenvalues reported.
Fail: any of those fails.
Search budget: eps grid of 40 values; root-finding from 12 starting points each. Stop after grid.
"""
import json
import numpy as np
from scipy.optimize import fsolve


def betas(a, eps):
    ag, ay = a
    bg = ag**2 * (4/3*eps + (25 + 26/3*eps)*ag - 2*(11/2 + eps)**2*ay)
    by = ay * ((13 + 2*eps)*ay - 6*ag)
    return np.array([bg, by])


def jac_analytic(a, eps):
    ag, ay = a
    c = 4/3*eps; d = 25 + 26/3*eps; e = 2*(11/2 + eps)**2
    dbg_dag = 2*ag*(c + d*ag - e*ay) + ag**2*d
    dbg_day = -ag**2*e
    dby_dag = -6*ay
    dby_day = (13 + 2*eps)*ay - 6*ag + (13 + 2*eps)*ay
    return np.array([[dbg_dag, dbg_day], [dby_dag, dby_day]])


def jac_fd(a, eps, h=1e-7):
    J = np.zeros((2, 2))
    for j in range(2):
        d = np.zeros(2); d[j] = h
        J[:, j] = (betas(a + d, eps) - betas(a - d, eps)) / (2*h)
    return J


def find_fp(eps, rng, n_start=12):
    found = []
    for _ in range(n_start):
        x0 = rng.uniform(0.01, 1.5, 2) * max(abs(eps), 0.05)
        sol, info, ier, _ = fsolve(lambda a: betas(a, eps) / np.maximum(np.abs(a), 1e-12)**0, x0, full_output=True, xtol=1e-14)
        if ier == 1 and np.linalg.norm(betas(sol, eps)) < 1e-12 and sol[0] > 1e-9 and sol[1] > 1e-9:
            if not any(np.allclose(sol, f, atol=1e-8) for f in found):
                found.append(sol)
    return found


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    out = {"frozen_spec": __doc__, "rows": []}
    eps_grid = [e for e in np.linspace(-0.2, 0.5, 40)]
    for eps in eps_grid:
        fps = find_fp(eps, rng)
        for fp in fps:
            Ja, Jf = jac_analytic(fp, eps), jac_fd(fp, eps)
            ev = np.linalg.eigvals(Ja)
            out["rows"].append({"eps": float(eps), "alpha_g": float(fp[0]), "alpha_y": float(fp[1]),
                                "eigs": [complex(x).real for x in ev], "eig_imag_max": float(np.abs(ev.imag).max()),
                                "n_negative(relevant)": int((ev.real < 0).sum()),
                                "jac_fd_err": float(np.abs(Ja - Jf).max())})
        if not fps:
            out["rows"].append({"eps": float(eps), "no_positive_fp": True})
    pos = [r for r in out["rows"] if r.get("eps", -1) > 0 and "alpha_g" in r]
    neg = [r for r in out["rows"] if r.get("eps", 1) < 0]
    # NLO vs LO coefficient comparison at small eps
    small = min(pos, key=lambda r: r["eps"]) if pos else None
    out["checks"] = {
        "fp_found_for_eps_gt0": len(pos) > 0,
        "n_fp_rows_eps_gt0": len(pos),
        "control_eps_lt0_has_positive_fp": any("alpha_g" in r for r in neg),
        "max_jac_fd_err": max((r["jac_fd_err"] for r in out["rows"] if "jac_fd_err" in r), default=None),
        "max_eig_imag": max((r["eig_imag_max"] for r in out["rows"] if "eig_imag_max" in r), default=None),
        "negative_eig_counts": sorted({r["n_negative(relevant)"] for r in pos}),
        "smallest_eps_row": small,
        "ratio_alpha_g_over_eps_smallest": (small["alpha_g"] / small["eps"]) if small else None,
        "ratio_alpha_y_over_eps_smallest": (small["alpha_y"] / small["eps"]) if small else None,
    }
    json.dump(out, open("results/R07a_litim_sannino.json", "w"), indent=1)
    print(json.dumps(out["checks"], indent=1))
