"""R02c — what constrains the number of generations n_g beyond anomaly cancellation (which constrains nothing, see R02)?

FROZEN SPEC: Hypothesis: asymptotic freedom (AF) of SU(3),SU(2) and CP violation via CKM phase bound n_g from both sides.
Inputs: SM gauge group & rep content per generation (fixed), one Higgs doublet (n_H=1, also scanned 1..4). Assumptions (EACH is an extra input,
NOT derived): (A1) SU(2) and SU(3) must be asymptotically free (not required by data; U(1) has a Landau pole anyway);
(A2) CP violation requires a physical CKM phase: N_CP = (n_g-1)(n_g-2)/2 >= 1 (assumes only SM Yukawa structure, minimal flavour).
One-loop b_i (beta = -b_i g^3/16pi^2 convention flipped: b>0 means NOT AF for sign below): b1=4/3 n_g + n_H/10, b2=-22/3+4/3 n_g+n_H/6, b3=-11+4/3 n_g.
Baseline check: n_g=3,n_H=1 must give (41/10,-19/6,-7). Pass: baseline reproduced; bound derived exactly. Fail: baseline mismatch.
"""
import sympy as sp, json
ng, nH = sp.symbols("n_g n_H", positive=True)
b1 = sp.Rational(4, 3)*ng + nH/10; b2 = -sp.Rational(22, 3) + sp.Rational(4, 3)*ng + nH/6; b3 = -11 + sp.Rational(4, 3)*ng
base = [x.subs({ng: 3, nH: 1}) for x in (b1, b2, b3)]
assert base == [sp.Rational(41, 10), -sp.Rational(19, 6), -7], base
out = {"baseline_b(n_g=3,n_H=1)": [str(x) for x in base]}
for h in (1, 2, 3, 4):
    af2 = sp.solve(sp.Lt(b2.subs(nH, h), 0), ng); af3 = sp.solve(sp.Lt(b3.subs(nH, h), 0), ng)
    out[f"n_H={h}"] = {"SU2_AF": str(af2), "SU3_AF": str(af3),
                       "n_g_max_SU2": int(sp.floor((sp.Rational(22, 3) - sp.Rational(h, 6))*sp.Rational(3, 4) - sp.Rational(1, 10**9))),
                       "n_g_max_SU3": int(sp.floor(sp.Rational(33, 4) - sp.Rational(1, 10**9)))}
out["CP_phases(n_g)"] = {n: (n-1)*(n-2)//2 for n in range(1, 7)}
out["CKM_angles(n_g)"] = {n: n*(n-1)//2 for n in range(1, 7)}
out["allowed_n_g_under_A1_A2_nH=1"] = [n for n in range(1, 12) if (n-1)*(n-2)//2 >= 1 and b2.subs({ng: n, nH: 1}) < 0 and b3.subs(ng, n) < 0]
out["caveat"] = "A1 is not an observational requirement; A2 assumes minimal flavour structure. Result is a conditional bracket, not a derivation of n_g=3."
json.dump(out, open("results/R02c_ngen.json", "w"), indent=1); print(json.dumps(out, indent=1))
