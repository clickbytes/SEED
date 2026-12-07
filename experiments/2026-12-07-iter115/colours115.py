"""Iteration 115, as registered in docs/iterations/iter-115.md."""
import sympy as sp
yQ, yu, yd, yL, ye, yn = sp.symbols("yQ yu yd yL ye yn")
def anomalies(N, with_nu=False):
    fields = [(yQ, 2 * N), (yu, N), (yd, N), (yL, 2), (ye, 1)] + ([(yn, 1)] if with_nu else [])
    return [2 * yQ + yu + yd,                       # SU(N)^2 U(1)  (N >= 2; for N = 1 the condition is void)
            N * yQ + yL,                            # SU(2)^2 U(1)
            sum(m * y for y, m in fields),          # gravitational
            sum(m * y**3 for y, m in fields)]       # U(1)^3
print("== G1 solutions with y_e = 1, for N colours ==")
rows = {}
for N in range(1, 10):
    eqs = anomalies(N)
    if N == 1: eqs = eqs[1:]                        # SU(1) does not exist: drop the first condition
    sols = sp.solve([e.subs(ye, 1) for e in eqs], [yQ, yu, yd, yL], dict=True)
    sols_ = []
    for s in sols:
        if all(k in s for k in (yQ, yu, yd, yL)): sols_.append(s)
        else: sols_.append(s)
    rows[N] = sols_
    closed = {yL: sp.Rational(-1, 2), yQ: sp.Rational(1, 2 * N)}
    has_closed = any(all(s.get(k) == v for k, v in closed.items()) for s in sols_)
    print(f"  N={N}: {len(sols_)} solution(s); closed form (y_L = -1/2, y_Q = 1/(2N)) among them: {has_closed}; witten (N+1 even): {(N + 1) % 2 == 0}")
    for s in sols_:
        print("     ", {str(k): v for k, v in s.items()})
print("\n== G2 charges and baryons for the closed-form solution, odd and even N ==")
for N in range(1, 10):
    Qu = sp.Rational(N + 1, 2 * N); Qd = sp.Rational(1 - N, 2 * N)
    charges = sorted({n_u * Qu + (N - n_u) * Qd for n_u in range(N + 1)})
    integer = all(q.q == 1 for q in charges)
    plus1 = any(q == 1 for q in charges)
    neutral_atom = plus1                                  # a +1 baryon plus an electron
    print(f"  N={N}: Q_u={Qu}, Q_d={Qd}; baryon charges {[str(q) for q in charges]}; all integer: {integer}; +1 baryon (neutral atom with the electron): {plus1}")
print("\n== G3 with a right-handed neutrino singlet of hypercharge y_n (N = 3, y_e = 1) ==")
N = 3
eqs = [e.subs(ye, 1) for e in anomalies(N, with_nu=True)]
sols = sp.solve(eqs, [yQ, yu, yd, yL, yn], dict=True)
for s in sols: print("  ", {str(k): v for k, v in s.items()})
free = [s for s in sols if any(v.free_symbols for v in s.values())]
print("  families with a free parameter:", len(free), "of", len(sols))
# neutrino charge in the family: nu_L has charge T3 + y_L = 1/2 + y_L, nu_R has charge y_n
for s in sols:
    yl = s.get(yL, yL); yn_ = s.get(yn, yn)
    print("   nu_L charge", sp.simplify(sp.Rational(1, 2) + yl), "; nu_R charge", sp.simplify(yn_))
print("\n== generation count and asymptotic freedom (context) ==")
print("  anomaly conditions are sums over fields of one generation: identical for every generation, so they do not fix 3.")
for N in range(2, 10): print(f"  N_c={N}: asymptotic freedom needs N_f < {sp.Rational(11 * N, 2)}", end=";")
print()
