"""Iteration 1 positive and negative controls (thresholds: docs/iterations/iter-01.md).

P1 Balmer, P2 baryons, P3 planted laws and false alarms, P4 Titius-Bode.
usage: python controls.py [p1|p2|p3|p4|all]
"""

from __future__ import annotations

import itertools
import math
import sys
import time

import numpy as np

from seed import fit

RNG = np.random.default_rng(20261206)


def evaluate(expr: str, n) -> np.ndarray:
    return eval(expr.replace("^", "**"), {"__builtins__": {}}, {"n": np.asarray(n, dtype=float)})


def section(t: str) -> None:
    print("\n" + "=" * 78 + f"\n{t}\n" + "=" * 78, flush=True)


# --------------------------------------------------------------------------
def p1() -> bool:
    section("P1 - hydrogen Balmer lines: can the search recover 1/4 - 1/n^2 ?")
    grid = [3, 4, 5, 6]
    lam = np.array([656.4614, 486.2721, 434.1692, 410.2892])   # vacuum nm, H-alpha..H-delta (recalled)
    print("data: vacuum wavelengths (nm) of H-alpha..H-delta; the search sees 1/lambda up to a constant.")
    sp = fit.build(grid, leaves=("n", 1, 2, 3, 4), max_leaves=5)
    print(f"grammar: leaves n,1,2,3,4; + - * / ^; up to 5 leaves; {sp.size:,} distinct shapes")
    res = fit.search(sp, 1 / lam, "scale", n_null=500)
    truth = [0.25 - 1 / n**2 for n in grid]
    ok = fit.same_shape(sp, res.row, truth)
    print(f"best shape        {res.expr}    max rel. deviation of y/f from constant: {res.error:.1e}")
    print(f"same shape as 1/4 - 1/n^2 : {ok}")
    print(f"p(chance)         {res.p_chance:.4f}   (500 nulls, jitter +-50%)")
    for e, v in res.runner_ups:
        print(f"  runner-up       {e:<28}{v:.1e}")
    passed = ok and res.p_chance < 0.01
    print(f"\nP1 {'PASS' if passed else 'FAIL'}")
    return passed


# --------------------------------------------------------------------------
def p3(null: str = "jitter", label: str = "P3") -> tuple[bool, dict]:
    section(f"{label} - planted laws: recall and false-alarm rate (null = {null})")
    grid = [1, 2, 3, 4, 5, 6]
    sp = fit.build(grid, leaves=("n", 1, 2, 3, 4), max_leaves=5)
    print(f"shapes: {sp.size:,}  (grid n = 1..6, scale mode, 100 nulls, p < 0.01 means 0 of 100 nulls matched)")
    cand = np.flatnonzero((sp.leaf_count >= 2) & (sp.leaf_count <= 4)
                          & (np.abs(sp.values) > 1e-3).all(axis=1) & (np.abs(sp.values) < 1e6).all(axis=1)
                          & (sp.values > 0).all(axis=1))
    truths = RNG.choice(cand, size=12, replace=False)
    print("planted shapes: " + ", ".join(sp.expr(int(r)) for r in truths[:6]) + ", ...")
    noises = [1e-4, 1e-3, 1e-2, 5e-2]
    table = {s: [0, 0] for s in noises}
    t0 = time.time()
    for s in noises:
        for r in truths:
            f = sp.values[int(r)]
            y = 3.7 * f * (1 + s * RNG.standard_normal(len(f)))
            res = fit.search(sp, y, "scale", n_null=100, null=null)
            table[s][0] += fit.same_shape(sp, res.row, f)
            table[s][1] += res.p_chance < 0.01
        print(f"  noise {s:.0e}: done ({time.time() - t0:.0f} s)", flush=True)
    print(f"\n{'noise':>8}{'recall (true shape best)':>28}{'detection (p<0.01)':>24}")
    for s in noises:
        print(f"{s:>8.0e}{table[s][0] / len(truths):>28.0%}{table[s][1] / len(truths):>24.0%}")

    fa = {"unordered": 0, "monotone": 0}
    trials = 40
    for kind in fa:
        for _ in range(trials):
            y = np.exp(RNG.uniform(0, 3, size=6))
            if kind == "monotone":
                y = np.sort(y)
            fa[kind] += fit.search(sp, y, "scale", n_null=100, null=null).p_chance < 0.01
    print(f"\nfalse alarms on random data (p < 0.01): unordered {fa['unordered']}/{trials}, "
          f"monotone {fa['monotone']}/{trials}")
    rec = min(table[s][0] / len(truths) for s in noises if s <= 1e-3)
    det = min(table[s][1] / len(truths) for s in noises if s <= 1e-3)
    far = max(v / trials for v in fa.values())
    passed = rec >= 0.8 and det >= 0.8 and far <= 0.05
    print(f"\nrecall at noise <= 1e-3: {rec:.0%}; detection: {det:.0%}; worst false-alarm rate: {far:.1%}")
    print(f"{label} {'PASS' if passed else 'FAIL'}")
    return passed, {"recall": rec, "detection": det, "false_alarm": far}


# --------------------------------------------------------------------------
def integer_relations(masses, names, rng, n_null=2000, bound=3):
    k = len(masses)
    vecs = [c for c in itertools.product(range(-bound, bound + 1), repeat=k)
            if any(c) and math.gcd(*[abs(x) for x in c]) == 1
            and next(x for x in c if x) > 0]
    V = np.array(vecs, dtype=float)

    def best(m):
        num = np.abs(V @ m)
        den = np.abs(V) @ m
        r = num / den
        i = int(np.argmin(r))
        return r[i], i

    m = np.array(masses, dtype=float)
    real, i = best(m)
    lo, hi = m.min(), m.max()
    wins = sum(best(np.sort(rng.uniform(lo, hi, size=k)))[0] <= real for _ in range(n_null))
    return real, vecs[i], (wins + 1) / (n_null + 1), len(vecs)


def p2() -> bool:
    section("P2 - baryon mass relations (the multi-number problem)")
    rng = np.random.default_rng(7)
    dec = [1232.0, 1383.7, 1531.8, 1672.45]
    octet = [938.92, 1115.68, 1193.15, 1318.28]
    print("masses in MeV (recalled, rounded; isospin averages for the octet)")
    for label, ms, names in (("decuplet D, S*, X*, W", dec, ["D", "S*", "X*", "W"]),
                             ("octet N, L, S, X", octet, ["N", "L", "S", "X"])):
        r, c, p, n = integer_relations(ms, names, rng)
        bits_needed = math.log2(n)
        bits_won = math.log2(1 / r)
        print(f"\n{label}")
        print(f"  best integer relation (coefficients |c|<=3, {n} candidates): {dict(zip(names, c))}")
        print(f"  relative residual {r:.2e}   p(chance, same search on random mass sets) = {p:.3f}")
        print(f"  crude bit count: {bits_won:.1f} bits won vs {bits_needed:.1f} to choose among the candidates;"
              f" the null above decides, and it says {'chance level' if p > 0.05 else 'not chance'}")
    gmo = 2 * (octet[0] + octet[3]) - (3 * octet[1] + octet[2])
    print(f"\nknown relations, checked directly (not searched):")
    print(f"  Gell-Mann-Okubo 2(N+X) - (3L+S) = {gmo:.1f} MeV  ({abs(gmo) / (2 * (octet[0] + octet[3])):.2%} of 2(N+X))")
    sp1, sp2 = dec[1] - dec[0], dec[2] - dec[1]
    print(f"  decuplet spacings {sp1:.1f}, {sp2:.1f}, {dec[3] - dec[2]:.1f} MeV;"
          f" equal-spacing prediction of W from D,S*,X*: {dec[2] + (dec[2] - dec[1]):.0f} vs {dec[3]:.0f} measured")
    print("\nP2 is reported, not gated. Both real relations sit at the 0.5% level among four numbers:")
    print("a blind integer-relation search cannot tell them from chance (p ~ 0.4-0.6). They were found")
    print("by physics (SU(3) symmetry) saying where to look, not by search.")
    return True


# --------------------------------------------------------------------------
def p4() -> bool:
    section("P4 - Titius-Bode: a famous pattern that failed out of sample")
    names = ["Venus", "Earth", "Mars", "Ceres", "Jupiter", "Saturn", "Uranus"]
    n_in = [2, 3, 4, 5, 6, 7, 8]
    a_in = np.array([0.723, 1.000, 1.524, 2.77, 5.203, 9.537, 19.19])
    a_out, n_out = 30.07, 9                                     # Neptune
    sp = fit.build(n_in, leaves=("n", 1, 2, 3, 4), max_leaves=4)
    print(f"in-sample: Venus..Uranus (n = 2..8, 7 points); held out: Neptune (n = 9). {sp.size:,} shapes, affine fit.")
    res = fit.search(sp, a_in, "affine", n_null=300)
    f_in = evaluate(res.expr, n_in)
    Bc, Ac = np.polyfit(f_in, a_in, 1)
    pred = Ac + Bc * float(evaluate(res.expr, [n_out])[0])
    print(f"best shape        a = A + B * {res.expr}")
    print(f"  in-sample max relative residual {res.error:.1%};  p(chance) = {res.p_chance:.3f}")
    print(f"  held-out Neptune: predicted {pred:.1f} AU, actual {a_out} AU  ->  error {abs(pred - a_out) / a_out:.0%}")
    td = 0.4 + 0.3 * 2 ** (np.array(n_in) - 2)
    print(f"  (classical Titius-Bode 0.4 + 0.3*2^(n-2): in-sample worst error "
          f"{np.max(np.abs(td - a_in) / a_in):.1%}; Neptune predicted {0.4 + 0.3 * 2 ** 7:.1f} AU)")
    print("\nThe instrument reports the held-out error next to the p-value; the in-sample p alone")
    print("would have called this a law. That is the case for A1 (frozen held-out split).")
    return True


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    out = {}
    if which in ("p1", "all"):
        out["p1"] = p1()
    if which in ("p2", "all"):
        out["p2"] = p2()
    if which in ("p4", "all"):
        out["p4"] = p4()
    if which in ("p3", "all"):
        out["p3"], _ = p3()
    if which in ("p3b", "all"):
        out["p3b (post hoc, matched null)"], _ = p3("matched", "P3b")
    print("\nsummary:", out)
