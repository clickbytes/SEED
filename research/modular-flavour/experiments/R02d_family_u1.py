"""R02d — dimension of the space of anomaly-free extra/gauged U(1) charge assignments, vs Yukawa texture.

FROZEN SPEC (before running)
Hypothesis: with generic (all-entries-nonzero) Yukawas the anomaly-free abelian charge space (incl. hypercharge) is 2-dimensional {Y, B-L} (needs nuc); with diagonal (flavour-conserving) Yukawas it
  grows to 4 ({Y, B-L, L_e-L_mu, L_mu-L_tau} type) — i.e. flavour structure of the Yukawas is what restricts abelian symmetries, anomaly cancellation alone does not.
Inputs: SM gauge group, 3 generations of Q,uc,dc,L,ec and 3 nuc (fixed), Higgs doublet H (charge qH). Charges are real numbers of an abelian U(1)' commuting with the SM.
Equations: linear: SU3^2 U1', SU2^2 U1', grav^2 U1' ; mixed with hypercharge Y: U1_Y^2 U1' (linear in q', quadratic in Y fixed) and U1_Y U1'^2 (quadratic in q'); cubic U1'^3.
  Yukawa invariance: for each ALLOWED entry (i,j): q_Qi + q_uj - qH' ... pattern generic = all (i,j) allowed; diagonal = only i=j allowed (up, down, charged lepton, Dirac neutrino).
  Majorana mass for nuc NOT assumed (B-L unbroken at this level), so no constraint from M_R (declared; adding generic M_R would break B-L and remove it).
Computation: 1) solve LINEAR constraints (3 SM-anomaly + U1_Y^2 U1' + Yukawa) -> nullspace dimension d_lin (exact, sympy rational). 2) on that nullspace test whether the quadratic (Y U1'^2) and cubic (U1'^3) polynomials vanish identically;
  if not, report the dimension of the largest subspace found by solving them (via sympy solve on the parametrised space, dimension of solution set).
Baseline: SM hypercharge must be in the solution set (instrument check); a random vector must violate.
Pass: dimensions as hypothesised (2 generic, 4 diagonal). Fail: otherwise (report whatever is found). Budget: exact algebra only.
"""
import itertools, json
import sympy as sp

def run(texture):
    q = {}
    names = []
    for kind in ("Q", "u", "d", "L", "e", "n"):
        for i in range(3):
            q[(kind, i)] = sp.Symbol(f"q{kind}{i}"); names.append(q[(kind, i)])
    qH = sp.Symbol("qH"); names.append(qH)
    # SM hypercharges (for mixed anomalies); n has Y=0; uc,dc,ec,nuc are left-handed antiparticles with Y: u:-2/3, d:+1/3, e:+1
    Y = {"Q": sp.Rational(1, 6), "u": -sp.Rational(2, 3), "d": sp.Rational(1, 3), "L": -sp.Rational(1, 2), "e": 1, "n": 0}
    mult = {"Q": 6, "u": 3, "d": 3, "L": 2, "e": 1, "n": 1}
    su3 = {"Q": 2, "u": 1, "d": 1, "L": 0, "e": 0, "n": 0}      # multiplicity in SU(3)^2 index sum (dim of SU(2) * T(3)): Q:2 doublet comps, u,d:1
    su2 = {"Q": 3, "L": 1}
    eqs = []
    eqs.append(sum(su3[k]*q[(k, i)] for k in su3 for i in range(3)))                       # SU3^2 U1'
    eqs.append(sum(su2[k]*q[(k, i)] for k in su2 for i in range(3)))                       # SU2^2 U1'
    eqs.append(sum(mult[k]*q[(k, i)] for k in mult for i in range(3)))                     # grav^2 U1'
    eqs.append(sum(mult[k]*Y[k]**2*q[(k, i)] for k in mult for i in range(3)))             # Y^2 U1'
    quad = sum(mult[k]*Y[k]*q[(k, i)]**2 for k in mult for i in range(3))                  # Y U1'^2 (nonlinear)
    cub = sum(mult[k]*q[(k, i)]**3 for k in mult for i in range(3))                        # U1'^3 (nonlinear)
    allowed = [(i, j) for i in range(3) for j in range(3)] if texture == "generic" else [(i, i) for i in range(3)]
    for i, j in allowed:
        eqs.append(q[("Q", i)] + q[("u", j)] + qH)       # Q uc Ht-like: Higgs charge sign convention absorbed
        eqs.append(q[("Q", i)] + q[("d", j)] - qH)
        eqs.append(q[("L", i)] + q[("e", j)] - qH)
        eqs.append(q[("L", i)] + q[("n", j)] + qH)
    A = sp.Matrix([[sp.diff(e, v) for v in names] for e in eqs])
    ns = A.nullspace()
    d_lin = len(ns)
    # parametrise and test nonlinear conditions
    t = sp.symbols(f"t0:{d_lin}"); vec = sum((t[k]*ns[k] for k in range(d_lin)), sp.zeros(len(names), 1))
    sub = dict(zip(names, list(vec)))
    qd, cd = sp.expand(quad.subs(sub)), sp.expand(cub.subs(sub))
    return {"texture": texture, "d_linear": d_lin, "quad_identically_zero": qd == 0, "cubic_identically_zero": cd == 0,
            "quad": str(qd)[:200], "cubic": str(cd)[:200]}

if __name__ == "__main__":
    out = {"frozen_spec": __doc__, "runs": [run("generic"), run("diagonal")]}
    json.dump(out, open("results/R02d_family_u1.json", "w"), indent=1)
    for r in out["runs"]: print(r)
