"""Erratum to iterations 114 and 115 (after an external review, 2026-12-07).

All fields are left-handed Weyl fields: Q, u^c, d^c, L, e^c and optionally nu^c (the conjugate of the right-handed
neutrino, so the physical right-handed neutrino has hypercharge -y_nc). The Higgs doublet H has hypercharge Y_H, fixed to
1/2 as the convention that makes Q = T3 + Y the unbroken generator. Gauge-invariant Yukawa terms (hypercharge sums):
    e:  L H^dagger e^c   y_L + y_e - Y_H = 0
    u:  Q H u^c          y_Q + y_u + Y_H = 0
    d:  Q H^dagger d^c   y_Q + y_d - Y_H = 0
    nu: L H nu^c         y_L + y_nc + Y_H = 0
Anomaly conditions as in iteration 115 (N colours): SU(N)^2 U(1), SU(2)^2 U(1), gravitational, U(1)^3.
"""
import sympy as sp

yQ, yu, yd, yL, ye, yn = sp.symbols("yQ yu yd yL ye yn")
Q = sp.Rational(1, 2)


def anomalies(N, nu):
    fields = [(yQ, 2 * N), (yu, N), (yd, N), (yL, 2), (ye, 1)] + ([(yn, 1)] if nu else [])
    return [2 * yQ + yu + yd, N * yQ + yL, sum(m * y for y, m in fields), sum(m * y ** 3 for y, m in fields)]


def yukawa(nu, YH=Q):
    eqs = [yL + ye - YH, yQ + yu + YH, yQ + yd - YH]
    return eqs + ([yL + yn + YH] if nu else [])


print("== 1. anomalies with the Higgs couplings imposed (Y_H = 1/2), N colours ==")
for nu in (False, True):
    print(f"-- {'with' if nu else 'without'} a nu^c with a Dirac Yukawa")
    for N in range(1, 10):
        eqs = anomalies(N, nu)
        if N == 1:
            eqs = eqs[1:]
        unknowns = [yQ, yu, yd, yL, ye] + ([yn] if nu else [])
        sols = sp.solve(eqs + yukawa(nu), unknowns, dict=True)
        out = []
        for s in sols:
            out.append({str(k): v for k, v in s.items()})
        print(f"  N={N}: {len(sols)} solution(s)", out if len(out) <= 3 else out[:3])

print("\n== 2. the branch iteration 114 dropped: y_Q = y_L = y_e = 0, y_u = -y_d (anomalies only, N = 3) ==")
b = {yQ: 0, yL: 0, ye: 0, yd: -yu}
print("   anomaly residues on the branch:", [sp.simplify(e.subs(b)) for e in anomalies(3, False)], "(all zero: the branch solves the anomaly equations)")
print("   electron Yukawa on the branch: y_L + y_e - Y_H =", (0 + 0 - Q), "!= 0 for Y_H = 1/2: excluded as soon as the electron may get its mass from H")

print("\n== 3. hydrogen and deuterium charges in three models (N = 3) ==")
eps = sp.Symbol("epsilon")
# SM charges with an added generator X: Q' = Q + eps X.  B-L: baryon 1, electron -1.  Le-Lmu: electron +1 (muon not involved).
def charges(model):
    # (constituent: electric charge in the standard assignment, X charge)
    base = {"p": (1, 0), "n": (0, 0), "e": (-1, 0)}
    if model == "B-L":
        base = {"p": (1, 1), "n": (0, 1), "e": (-1, -1)}
    if model == "Le-Lmu":
        base = {"p": (1, 0), "n": (0, 0), "e": (-1, 1)}
    return {k: q + (eps * x if model != "standard" else 0) for k, (q, x) in base.items()}
print(f"   {'model':10s} {'H = p + e':>10s} {'D = p + n + e':>14s} {'q_D - q_H = q_n':>16s}")
for m in ("standard", "B-L", "Le-Lmu"):
    c = charges(m)
    H, D = sp.simplify(c["p"] + c["e"]), sp.simplify(c["p"] + c["n"] + c["e"])
    print(f"   {m:10s} {str(H):>10s} {str(D):>14s} {str(sp.simplify(D - H)):>16s}")
print("   check on the one-parameter family of section 1 (with nu^c, N = 3): y_Q = 1/6 + a/3, y_L = -1/2 - a")
a = sp.Symbol("a")
yq_, yl_ = sp.Rational(1, 6) + a / 3, -sp.Rational(1, 2) - a
Qu, Qd, Qe = Q + yq_, -Q + yq_, -Q + yl_            # Q = T3 + Y; electron: T3 = -1/2, hypercharge of L
qH, qD = sp.simplify(2 * Qu + Qd + Qe), sp.simplify(3 * Qu + 3 * Qd + Qe)      # proton uud; deuteron = proton + neutron (udd)
print(f"   hydrogen charge {qH}, deuterium charge {qD}, neutron charge {sp.simplify(Qu + 2 * Qd)}")
Nn, nu_ = sp.symbols("N n_u")
qb = nu_ * (Q + yQ) + (Nn - nu_) * (-Q + yQ) + (-Q + yL)
print("   N colours, a baryon with n_u up quarks plus the electron, using N y_Q + y_L = 0:", sp.simplify(qb.subs(yL, -Nn * yQ)), "(zero for n_u = (N + 1)/2, whatever y_Q; this fixes the charge of the system, not that the atom exists)")

print("\n== 4. N = 1 and generations ==")
print("   N = 1: the SU(N)^2 U(1) condition is void and iteration 115 section G1 gives a one-parameter family, not the closed form;")
print("   the formula Q_u = (N + 1) / (2 N) used in G2 for N = 1 (Q_u = 1, Q_d = 0) was not derived by G1.")
print("   Witten: with n_g identical generations the number of doublets is n_g (N + 1); an even n_g allows every N.")
