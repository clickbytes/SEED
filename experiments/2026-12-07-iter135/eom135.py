"""Iteration 135 (plan: docs/iterations/iter-135.md): which equations of motion do rotations, Lorentz boosts and
Galilean boosts allow? Review-128 item 7, route 1.

Method 1 (jets): real scalar u; jet coordinates to order 2; polynomials of degree 1 and 2 with constant coefficients;
dimension of the subspace invariant under the infinitesimal generators (exact rational arithmetic).
Method 2 (symbols): linear constant-coefficient operators L(p) of order <= 2; invariance = vanishing commutator with
each generator, as a polynomial identity in p; Galilean boosts with the phase rule of mass m (m = 0: real scalar).
Run: python -I experiments/2026-12-07-iter135/eom135.py
"""
import itertools

import sympy as sp

I = sp.I


# ---------------------------------------------------------------- method 1: jets
def jets(n):
    """Jet multi-indices to order 2 for coordinates 0..n (0 = time)."""
    D = n + 1
    return [()] + [(a,) for a in range(D)] + list(itertools.combinations_with_replacement(range(D), 2))


def jet_generator(M, J):
    """v'_j = v_j + eps * sum_l G[j][l] v_l for x' = x + eps M x and a scalar field (u'(x') = u(x)):
    d'_mu = d_mu - eps M[nu][mu] d_nu."""
    idx = {j: k for k, j in enumerate(J)}
    G = [[0] * len(J) for _ in J]
    for k, j in enumerate(J):
        for a in range(len(j)):
            for nu in range(len(M)):
                c = -M[nu][j[a]]
                if c:
                    new = tuple(sorted(j[:a] + (nu,) + j[a + 1:]))
                    G[k][idx[new]] += c
    return G


def monomials(nj, d):
    return list(itertools.combinations_with_replacement(range(nj), d))


def action_matrix(G, monos):
    """Matrix of the derivation induced by G on polynomials spanned by `monos` (columns: monomials acted on)."""
    pos = {m: i for i, m in enumerate(monos)}
    A = sp.zeros(len(monos), len(monos))
    for col, m in enumerate(monos):
        for a in range(len(m)):
            for l, g in enumerate(G[m[a]]):
                if g:
                    new = tuple(sorted(m[:a] + (l,) + m[a + 1:]))
                    A[pos[new], col] += g
    return A


def invariant_space(Gs, monos, extra_zero=()):
    """Basis of coefficient vectors over `monos` killed by every generator (optionally forcing listed monomials to 0)."""
    blocks = [action_matrix(G, monos) for G in Gs]
    for i in extra_zero:
        row = sp.zeros(1, len(monos)); row[0, i] = 1; blocks.append(row)
    A = sp.Matrix.vstack(*blocks) if blocks else sp.zeros(1, len(monos))
    return A.nullspace()


def coord_gen(D, kind, a, b=None):
    M = [[0] * D for _ in range(D)]
    if kind == "rot":
        M[a][b] = 1; M[b][a] = -1
    elif kind == "lorentz":
        M[0][a] = 1; M[a][0] = 1          # t -> t + eps x_a, x_a -> x_a + eps t (c = 1)
    elif kind == "galilei":
        M[a][0] = 1                        # x_a -> x_a + eps t
    return M


def groups(n):
    D = n + 1
    sp_idx = range(1, D)
    R = [coord_gen(D, "rot", a, b) for a, b in itertools.combinations(sp_idx, 2)]
    L = [coord_gen(D, "lorentz", a) for a in sp_idx]
    G = [coord_gen(D, "galilei", a) for a in sp_idx]
    return {"R": R, "R+L": R + L, "R+G": R + G}


def jet_symbols(J):
    names = "txyz"
    return [sp.Symbol("u" + ("_" + "".join(names[i] for i in j) if j else "")) for j in J]


def is_invariant(expr, Gs, J, V):
    """Direct check of a planted expression: the induced variation vanishes for every generator."""
    for M in Gs:
        G = jet_generator(M, J)
        delta = sum(sp.diff(expr, V[k]) * sum(G[k][l] * V[l] for l in range(len(J))) for k in range(len(J)))
        if sp.expand(delta) != 0:
            return False
    return True


# ---------------------------------------------------------------- method 2: symbols
def symbol_space(n, kind, m=0):
    """Basis of operators L(p) of order <= 2 (coefficient vectors over the monomials of p) invariant under the
    rotations and, for kind 'L' or 'G', the boosts; m is the mass of the Galilean phase rule."""
    D = n + 1
    p = sp.symbols("p0:%d" % D)
    basis = [sp.Integer(1)] + list(p) + [p[a] * p[b] for a, b in itertools.combinations_with_replacement(range(D), 2)]
    c = sp.symbols("c0:%d" % len(basis))
    L = sum(ci * bi for ci, bi in zip(c, basis))
    conds = []
    for a, b in itertools.combinations(range(1, D), 2):
        conds.append(p[a] * sp.diff(L, p[b]) - p[b] * sp.diff(L, p[a]))
    for a in range(1, D):
        if kind == "L":
            conds.append(p[a] * sp.diff(L, p[0]) + p[0] * sp.diff(L, p[a]))
        elif kind == "G":
            conds.append(-p[a] * sp.diff(L, p[0]) + I * m * sp.diff(L, p[a]))
    rows = []
    for e in conds:
        for _, cf in sp.Poly(sp.expand(e), *p).terms():
            rows.append([cf.coeff(ci) for ci in c])
    A = sp.Matrix(rows) if rows else sp.zeros(1, len(c))
    ns = A.nullspace()
    return [sp.expand(sum(v[i] * basis[i] for i in range(len(basis)))) for v in ns], p


def symbol_ok(n, kind, m, L):
    """Planted check for method 2: the commutator conditions vanish for the given L(p)."""
    D = n + 1
    p = sp.symbols("p0:%d" % D)
    Lp = L(p)
    for a, b in itertools.combinations(range(1, D), 2):
        if sp.expand(p[a] * sp.diff(Lp, p[b]) - p[b] * sp.diff(Lp, p[a])) != 0:
            return False
    for a in range(1, D):
        e = (p[a] * sp.diff(Lp, p[0]) + p[0] * sp.diff(Lp, p[a])) if kind == "L" else (-p[a] * sp.diff(Lp, p[0]) + I * m * sp.diff(Lp, p[a]))
        if kind in ("L", "G") and sp.expand(e) != 0:
            return False
    return True


if __name__ == "__main__":
    out = {}
    print("METHOD 1 (jets), 3+1 dimensions, real scalar")
    n = 3; J = jets(n); V = jet_symbols(J); gr = groups(n)
    print(f"  jet coordinates: {len(J)}; monomials of degree 1 and 2: {len(monomials(len(J), 1))} + {len(monomials(len(J), 2))} = {len(monomials(len(J), 1)) + len(monomials(len(J), 2))}")
    for name, Ms in gr.items():
        Gs = [jet_generator(M, J) for M in Ms]
        ks = []
        for d in (1, 2):
            monos = monomials(len(J), d)
            ks.append(len(invariant_space(Gs, monos)))
            if d == 2 and name == "R+G":
                tmon = [i for i, m in enumerate(monos) if any(0 in J[k] for k in m)]
                no_t = len(invariant_space(Gs, monos, tmon))
                print(f"  R+G degree 2: invariants {ks[-1]}; of these without any time derivative {no_t}")
            if d == 1 and name == "R+G":
                monos1 = monos
                tmon1 = [i for i, m in enumerate(monos1) if any(0 in J[k] for k in m)]
                print(f"  R+G degree 1: invariants {ks[-1]}; of these without any time derivative {len(invariant_space(Gs, monos1, tmon1))}")
        out[name] = ks
        print(f"  {name:5s}: degree 1: {ks[0]}, degree 2: {ks[1]}, total {sum(ks)} of 135")
    # degree-1 bases in readable form
    for name, Ms in gr.items():
        Gs = [jet_generator(M, J) for M in Ms]
        b = invariant_space(Gs, monomials(len(J), 1))
        print(f"  {name} degree-1 basis: " + "; ".join(str(sum(v[i] * V[i] for i in range(len(J)))) for v in b))

    print("\nMETHOD 2 (symbols), 3+1 dimensions: linear operators of order <= 2")
    sym = {}
    for name, kind, m in (("R", "R", 0), ("R+L", "L", 0), ("R+G", "G", 0), ("R+B(1)", "G", 1), ("R+B(2)", "G", 2)):
        b, p = symbol_space(3, kind, m)
        sym[name] = len(b)
        print(f"  {name:7s}: dimension {len(b)}; basis: " + "; ".join(str(e) for e in b) + "   (p0 = d_t)")

    print("\nGATES")
    g0 = out["R"] == [4, 14] and out["R+L"] == [2, 5]
    print(f"  E-G0 hand counts R 4+14, R+L 2+5: {out['R']}, {out['R+L']} -> {'met' if g0 else 'NOT MET'}")
    g1 = all(out[k][0] == sym[k] for k in ("R", "R+L", "R+G"))
    print(f"  E-G1 degree-1 counts agree between methods: " + ", ".join(f"{k} {out[k][0]}/{sym[k]}" for k in ("R", "R+L", "R+G")) + f" -> {'met' if g1 else 'NOT MET'}")
    s = dict(zip([str(v) for v in V], V))
    lap = s["u_xx"] + s["u_yy"] + s["u_zz"]
    planted = [
        ("wave operator u_tt - Lap u in R+L", is_invariant(s["u_tt"] - lap, gr["R+L"], J, V), True),
        ("Lap u in R+G", is_invariant(lap, gr["R+G"], J, V), True),
        ("heat operator u_t - Lap u in R+G", is_invariant(s["u_t"] - lap, gr["R+G"], J, V), False),
        ("i d_t + Lap/2 in R+B(1)", symbol_ok(3, "G", 1, lambda p: I * p[0] + (p[1]**2 + p[2]**2 + p[3]**2) / 2), True),
        ("i d_t + Lap/4 in R+B(2)", symbol_ok(3, "G", 2, lambda p: I * p[0] + (p[1]**2 + p[2]**2 + p[3]**2) / 4), True),
        ("i d_t + Lap in R+B(1)", symbol_ok(3, "G", 1, lambda p: I * p[0] + (p[1]**2 + p[2]**2 + p[3]**2)), False),
    ]
    J1 = jets(1); V1 = jet_symbols(J1); s1 = dict(zip([str(v) for v in V1], V1)); gr1 = groups(1)
    planted.append(("1+1: u_t u_xx - u_x u_tx invariant under the Galilean boost", is_invariant(s1["u_t"] * s1["u_xx"] - s1["u_x"] * s1["u_tx"], gr1["R+G"], J1, V1), True))
    g2 = True
    for lab, got, want in planted:
        g2 &= got == want
        print(f"  E-G2 {lab}: {got} (expected {want})")
    print(f"  E-G2 -> {'met' if g2 else 'NOT MET'}")

    print("\nCONTROL, 1+1 dimensions (method 1)")
    for name in ("R+L", "R+G"):
        Gs = [jet_generator(M, J1) for M in gr1[name]]
        ks = []
        for d in (1, 2):
            monos = monomials(len(J1), d)
            inv = invariant_space(Gs, monos)
            tmon = [i for i, m in enumerate(monos) if any(0 in J1[k] for k in m)]
            ks.append((len(inv), len(invariant_space(Gs, monos, tmon))))
        print(f"  {name}: degree 1: {ks[0][0]} invariants ({ks[0][1]} without time derivatives); degree 2: {ks[1][0]} ({ks[1][1]} without time derivatives); of {len(monomials(len(J1), 1)) + len(monomials(len(J1), 2))} monomials")
