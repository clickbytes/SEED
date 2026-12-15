"""R02 — Standard Model consistency reconstruction (anomalies, hypercharge, Yukawa).

FROZEN SPEC (written before running)
Hypothesis: gauge-anomaly cancellation + Yukawa invariance, for one generation of left-handed
  Weyl fermions with FIXED gauge group SU(3)xSU(2)xU(1) and FIXED representation content,
  determines hypercharges up to normalisation (possibly discrete branches).
Inputs (all declared, NOT derived): gauge group; rep content Q(3,2), uc(3b,1), dc(3b,1),
  L(1,2), ec(1,1) [+ optional nuc(1,1)]; Higgs is a doublet (1,2); chirality assignment.
Assumptions: hypercharges are real numbers (no quantisation assumed); one generation;
  cubic anomalies via standard Dynkin index / dimension counts.
Prediction: (a) without Yukawas, anomaly eqs leave >=1 free continuous direction beyond
  overall scale OR discrete branches; (b) with SM Yukawas, a unique ray up to scale.
Baseline: SM hypercharges (1/6, -2/3, 1/3, -1/2, 1, [0]).
Controls: the SM point must satisfy every equation (instrument check); a perturbed point
  must violate them.
Pass: SM verified; solution-set dimension and discrete branches computed exactly (sympy).
Fail: SM point violates an equation (=> instrument bug).
Search budget: exact symbolic solve, no scanning. Stopping: when solution sets are listed.

Also checked: dependence on number of generations n_g, Witten SU(2) anomaly.
"""
import json
import sympy as sp

yQ, yu, yd, yL, ye, yn, yH = sp.symbols("yQ yu yd yL ye yn yH")


def anomalies(with_nu):
    # multiplicities: Q has 3 colours x 2 isospin; uc, dc have 3 colours; L has 2; ec, nuc 1
    A = {
        "SU3^2 U1": 2 * yQ + yu + yd,
        "SU2^2 U1": 3 * yQ + yL,
        "grav^2 U1": 6 * yQ + 3 * yu + 3 * yd + 2 * yL + ye + (yn if with_nu else 0),
        "U1^3": 6 * yQ**3 + 3 * yu**3 + 3 * yd**3 + 2 * yL**3 + ye**3 + (yn**3 if with_nu else 0),
    }
    return A


# Yukawa invariance, Higgs H with hypercharge yH, conventions: Q.uc.Htilde, Q.dc.H, L.ec.H, L.nuc.Htilde
YUK = {
    "up   Q uc Ht": yQ + yu - yH,
    "down Q dc H": yQ + yd + yH,
    "lept L ec H": yL + ye + yH,
}
YUK_NU = {"nu   L nuc Ht": yL + yn - yH}

SM = {yQ: sp.Rational(1, 6), yu: -sp.Rational(2, 3), yd: sp.Rational(1, 3),
      yL: -sp.Rational(1, 2), ye: 1, yn: 0, yH: sp.Rational(1, 2)}
# sign convention check: with Ht=conj(H) hypercharge -yH, up: yQ+yu-yH? SM: 1/6-2/3 = -1/2 -> yH=-1/2.
# We therefore let the script DETERMINE the sign consistently rather than assume it:
res = {"spec": __doc__.split("Prediction")[0].strip().splitlines()[0]}


def verify_sm():
    out = {}
    for name, e in anomalies(False).items():
        out[name] = sp.simplify(e.subs(SM))
    # find yH sign making all Yukawas vanish
    for s in (sp.Rational(1, 2), -sp.Rational(1, 2)):
        vals = {k: sp.simplify(v.subs({**SM, yH: s})) for k, v in YUK.items()}
        out[f"yukawa yH={s}"] = {k: str(v) for k, v in vals.items()}
    return {k: (str(v) if not isinstance(v, dict) else v) for k, v in out.items()}


def solve_case(with_nu, with_yuk):
    eqs = list(anomalies(with_nu).values())
    unknowns = [yQ, yu, yd, yL, ye] + ([yn] if with_nu else [])
    if with_yuk:
        eqs += list(YUK.values()) + (list(YUK_NU.values()) if with_nu else [])
        unknowns.append(yH)
    # fix overall scale by yQ = 1/6 (generic ray); also report yQ=0 branch separately
    out = {}
    for label, fix in (("yQ=1/6", {yQ: sp.Rational(1, 6)}), ("yQ=0", {yQ: 0})):
        sub = [e.subs(fix) for e in eqs]
        rest = [u for u in unknowns if u not in fix]
        sol = sp.solve(sub, rest, dict=True)
        out[label] = [{str(k): str(sp.simplify(v)) for k, v in s.items()} for s in sol]
    return out


if __name__ == "__main__":
    r = {"frozen_spec": __doc__}
    r["SM_control"] = verify_sm()
    # perturbed control must violate
    pert = {**SM, yu: sp.Rational(-2, 3) + sp.Rational(1, 100)}
    r["perturbed_control_violations"] = {k: str(sp.simplify(e.subs(pert))) for k, e in anomalies(False).items()}
    for with_nu in (False, True):
        for with_yuk in (False, True):
            key = f"nuc={with_nu}, yukawa={with_yuk}"
            r[key] = solve_case(with_nu, with_yuk)
    # generation dependence: every generation is identical => each anomaly scales by n_g; zero stays zero
    n = sp.symbols("n_g", positive=True)
    r["generation_note"] = ("Anomaly sums are linear in n_g for identical generations; they vanish for "
                            "any n_g if they vanish for one. Anomaly cancellation does NOT fix n_g.")
    r["witten_SU2"] = "doublets per generation: Q gives 3, L gives 1 => 4 (even) for any n_g: satisfied."
    json.dump(r, open("results/R02_anomaly.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in r.items() if k != "frozen_spec"}, indent=1))
