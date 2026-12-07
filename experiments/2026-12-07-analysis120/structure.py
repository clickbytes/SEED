"""What symmetry fixes and what it leaves: exact counts for docs/analysis-120.md. Derived (mathematics), not a gate.

A. Which interaction terms the gauge symmetry of the Standard Model allows, by operator dimension (field content only).
B. Whether one Higgs doublet can give mass to all fermions for every number of colours (from the anomaly solution of iteration 115).
C. Which number of colours lets one generation fit a simple group (SU(N+2) or SO(2N+4)).
D. Scales where the couplings cross pairwise (one loop, PDG inputs of data/pdg-2024) and the seesaw scale.
"""
import itertools, math
from fractions import Fraction as F
import sympy as sp

# ---- A. operators ------------------------------------------------------------------------------------------
# left-handed Weyl fields: name -> (triality, is doublet, hypercharge, B, L)
FERM = {"Q": (1, 1, F(1, 6), F(1, 3), 0), "u": (-1, 0, F(-2, 3), F(-1, 3), 0), "d": (-1, 0, F(1, 3), F(-1, 3), 0),
        "L": (0, 1, F(-1, 2), 0, 1), "e": (0, 0, F(1), 0, -1)}
def conj(f): t, dbl, y, b, l = f; return (-t, dbl, -y, -b, -l)
def build(extra=None):
    fl = dict(FERM); fl.update(extra or {})
    left = {k: v for k, v in fl.items()}; right = {k + "+": conj(v) for k, v in fl.items()}   # "+" marks the conjugate field
    scal = {"H": (0, 1, F(1, 2), 0, 0), "H+": (0, 1, F(-1, 2), 0, 0)}
    return left, right, scal
def invariant(fields, table):
    t = sum(table[f][0] for f in fields) % 3; dbl = sum(table[f][1] for f in fields) % 2; y = sum(table[f][2] for f in fields)
    return t == 0 and dbl == 0 and y == 0
def enumerate_ops(maxdim=6, extra=None):
    left, right, scal = build(extra); table = {**left, **right, **scal}; out = {}
    for nl in range(0, 5, 2):                      # an even number of unconjugated and of conjugated spinors: a Lorentz scalar without derivatives
        for nr in range(0, 5 - nl, 2):
            for ns in range(0, 7):
                dim = F(3, 2) * (nl + nr) + ns
                if dim > maxdim or nl + nr + ns == 0: continue
                for a in itertools.combinations_with_replacement(sorted(left), nl):
                    for b in itertools.combinations_with_replacement(sorted(right), nr):
                        for c in itertools.combinations_with_replacement(sorted(scal), ns):
                            fs = a + b + c
                            key = tuple(sorted(fs)); ckey = tuple(sorted(f[:-1] if f.endswith("+") else f + "+" for f in fs))
                            rep = min(key, ckey)                     # an operator and its Hermitian conjugate are one type
                            cls = (int(dim), nl + nr, ns)
                            d = out.setdefault(cls, {})
                            if rep in d: continue
                            dB = sum(table[f][3] for f in fs); dL = sum(table[f][4] for f in fs)
                            d[rep] = (invariant(fs, table), abs(dB), abs(dL))
    return out
ops = enumerate_ops()
print("A. field-content types that are Lorentz scalars without derivatives, and how many the gauge symmetry allows")
print(f"   {'dim':>3} {'fermions':>8} {'scalars':>7} {'candidates':>10} {'allowed':>8} {'allowed, B or L violated':>26}")
for cls in sorted(ops):
    d = ops[cls]; al = [k for k, v in d.items() if v[0]]; viol = [k for k in al if d[k][1] or d[k][2]]
    print(f"   {cls[0]:>3} {cls[1]:>8} {cls[2]:>7} {len(d):>10} {len(al):>8} {len(viol):>26}")
    if cls in ((3, 2, 0), (4, 2, 1), (5, 2, 2)) or (viol and cls[0] <= 6):
        for k in (al if cls[0] <= 5 else viol): print(f"         {' '.join(k):24s} dB = {d[k][1]}, dL = {d[k][2]}")
tot4 = sum(len(d) for c, d in ops.items() if c[0] <= 4 and c[1] == 2); al4 = sum(sum(v[0] for v in d.values()) for c, d in ops.items() if c[0] <= 4 and c[1] == 2)
print(f"   fermion terms up to dimension 4: {al4} allowed of {tot4} candidates; every allowed term conserves B and L: "
      f"{all(not (v[1] or v[2]) for c, d in ops.items() if c[0] <= 4 for v in d.values() if v[0])}")
low = lambda idx: min(c[0] for c, d in ops.items() for v in d.values() if v[0] and v[idx])
print(f"   lowest dimension of an allowed term that violates L: {low(2)}; that violates B: {low(1)}")
nu = enumerate_ops(maxdim=4, extra={"n": (0, 0, F(0), 0, -1)})
for cls in ((3, 2, 0), (4, 2, 1)):
    d = nu[cls]; al = [k for k, v in d.items() if v[0]]
    print(f"   with a neutrino singlet n: dim {cls[0]}: {len(al)} allowed of {len(d)}: {[' '.join(k) for k in al]}")

# ---- B. one doublet for all masses, any number of colours --------------------------------------------------
N = sp.symbols("N", positive=True)
yQ, yL, ye = 1 / (2 * N), sp.Rational(-1, 2), 1
yu, yd = -(N + 1) / (2 * N), (N - 1) / (2 * N)             # iteration 115, closed form (left-handed conjugates)
an = [sp.simplify(2 * yQ + yu + yd), sp.simplify(N * yQ + yL), sp.simplify(2 * N * yQ + N * yu + N * yd + 2 * yL + ye),
      sp.simplify(2 * N * yQ**3 + N * yu**3 + N * yd**3 + 2 * yL**3 + ye**3)]
yH = sp.simplify(-(yQ + yu))
print(f"\nB. anomaly coefficients of the closed form, any N: {an}; Higgs hypercharge fixed by the up-type term: {yH}")
print(f"   down-type term Q d H+ allowed: {sp.simplify(yQ + yd - yH) == 0}; lepton term L e H+ allowed: {sp.simplify(yL + ye - yH) == 0}  (for every N)")

# ---- C. unification and the number of colours --------------------------------------------------------------
print("\nC. one generation in a simple group: three independent counts")
print(f"   {'N_c':>3} {'dim antisym(N_c)':>17} {'= N_c ?':>8} {'SU(N_c+2) anomaly of antifund + antisym':>40} {'spinor of SO(2N_c+4)':>21} {'fermions 4N_c+4':>16}")
for n in range(1, 10):
    a = n * (n - 1) // 2; an_ = (n + 2 - 4) - 1; sp_ = 2 ** (n + 1); cnt = 4 * n + 4
    mark = "  <-- all three" if (a == n and an_ == 0 and sp_ == cnt) else ""
    print(f"   {n:>3} {a:>17} {str(a == n):>8} {an_:>40} {sp_:>21} {cnt:>16}{mark}")

# ---- D. scales ---------------------------------------------------------------------------------------------
ainv, s2, a_s, MZ = 127.930, 0.23129, 0.1180, 91.1876        # data/pdg-2024/values.md
a1, a2, a3 = 0.6 * (1 - s2) * ainv, s2 * ainv, 1 / a_s
b = (41 / 10, -19 / 6, -7.0)
cross = lambda ai, aj, bi, bj: MZ * math.exp(2 * math.pi * (ai - aj) / (bi - bj))
print(f"\nD. inverse couplings at M_Z: {a1:.2f}, {a2:.2f}, {a3:.2f}; one-loop Standard-Model crossings:")
for (i, j, ai, aj) in ((1, 2, a1, a2), (1, 3, a1, a3), (2, 3, a2, a3)):
    mu = cross(ai, aj, b[i - 1], b[j - 1]); print(f"   alpha_{i} = alpha_{j} at {mu:.1e} GeV (10^{math.log10(mu):.1f})")
v = 174.10; mnu = math.sqrt(2.513e-3) * 1e-9                  # GeV; sqrt of the larger splitting (memory value)
print(f"   seesaw scale v^2 / m_nu with v = {v} GeV and m_nu = {mnu*1e9:.3f} eV: {v*v/mnu:.1e} GeV (10^{math.log10(v*v/mnu):.1f}), for a coupling of order one")
print(f"   Planck mass 1.22e19 GeV (10^19.1); weak scale 10^2.2: the window between them is {19.1 - 2.2:.1f} decades")

# ---- E. how the number of flavour inputs grows with the number of generations ------------------------------
print("\nE. physical flavour parameters for n generations (Dirac neutrinos): two complex n x n mass matrices per sector,")
print("   4 n^2 real numbers, less the 3 n^2 - 1 removed by relabelling the three kinds of field: n^2 + 1 per sector")
print(f"   {'n':>2} {'masses':>7} {'angles':>7} {'CP phases':>10} {'per sector':>11} {'flavour inputs':>15} {'all inputs (13 + flavour)':>26}")
for n in range(1, 6):
    ang = n * (n - 1) // 2; ph = (n - 1) * (n - 2) // 2; per = 2 * n + ang + ph
    assert per == 4 * n * n - (3 * n * n - 1) == n * n + 1
    print(f"   {n:>2} {2 * n:>7} {ang:>7} {ph:>10} {per:>11} {2 * per:>15} {13 + 2 * per:>26}")
print("   (13 = 33 - 20: three gauge couplings, two Higgs numbers, theta_QCD, G, the cosmological term and five cosmological inputs)")
print("   asymptotic freedom of the strong force, 11 - 2 n_f / 3 > 0, allows at most", max(n for n in range(1, 20) if 11 - 2 * (2 * n) / 3 > 0), "generations")
