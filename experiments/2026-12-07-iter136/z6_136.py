"""Iteration 136, as registered in docs/iterations/iter-136.md: is every Z6-compatible anomaly-free chiral set the observed skeleton?

Reuses the enumeration of iteration 124 (content124.py) with three larger spaces:
  S1: 7 multiplets, the six types of iteration 124, |k| <= 12 (hypercharge k/6);
  S2: up to 6 multiplets, the six types, |k| <= 18;
  S3: up to 6 multiplets, the six types plus the SU(2) triplets (1,3), (3,3), (3bar,3), |k| <= 12.
Z6 compatibility as in review-128 section 5 (primitive normalisation, k = 3 z2 - 2 z3 mod 6, either sign of y),
with z2 = 0 for a triplet (the centre of SU(2) acts trivially on it).
Run: python z6_136.py  (writes nothing; print to stdout)
"""
import itertools, math, sys, time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-07-iter124"))
import content124 as c  # noqa: E402

BASE_TYPES = [(0, 1), (0, 2), (1, 1), (2, 1), (1, 2), (2, 2)]
TRIPLETS = [(0, 3), (1, 3), (2, 3)]
TRI = {0: 0, 1: 1, 2: 2}
TIDX = {1: 0, 2: 1, 3: 4}            # Dynkin index of the SU(2) representation, in units of the doublet's (1/2): 0, 1, 4


def configure(types, kmax):
    c.TYPES = list(types); c.KMAX = kmax

    def vals(t):
        col, d = c.TYPES[t]
        real_zero = col == 0 and d in (1, 3)                       # sterile singlet and real triplet at k = 0 have a mass of their own
        return [k for k in range(-kmax, kmax + 1) if not (real_zero and k == 0)]

    def coef(t):
        col, d = c.TYPES[t]
        return (d if col else 0, c.CDIM[col] * TIDX[d], c.CDIM[col] * d)   # SU3^2 U1, SU2^2 U1, gravitational and cubic weight
    c.vals = vals; c.coef = coef


def gen_sets(n):
    out = set()
    for sk in itertools.combinations_with_replacement(range(len(c.TYPES)), n):
        if not c.skeleton_ok(sk):
            continue
        rows = c.solve_skeleton(list(sk))
        if len(rows) == 0:
            continue
        rows = rows[c.chiral_mask(sk, rows)]
        rows = rows[(np.abs(rows).sum(1) > 0)]
        for r in rows:
            if c.primitive(r):
                out.add(c.canon(sk, r))
    return out


def z6(S):
    for s in (1, -1):
        if all((s * k - (3 * (c.TYPES[t][1] - 1) - 2 * TRI[c.TYPES[t][0]])) % 6 == 0 for t, k in S):
            return True
    return False


def skeleton(S):
    return tuple(sorted(c.TYPES[t] for t, _ in S))


def conj_skel(sk):
    return tuple(sorted(({1: 2, 2: 1, 0: 0}[col], d) for col, d in sk))


OBS = tuple(sorted([(1, 2), (2, 1), (2, 1), (0, 2), (0, 1)]))        # Q, u^c, d^c, L, e^c
OBS_CORE = tuple(sorted([(1, 2), (2, 1), (2, 1), (0, 2)]))


def observed_family(S):
    """Registered prediction: the set minus its colourless SU(2) singlets is the observed core (up to 3 <-> 3bar), and at least one such singlet is present."""
    sk = skeleton(S); core = tuple(x for x in sk if x != (0, 1)); n1 = len(sk) - len(core)
    return n1 >= 1 and (core == OBS_CORE or conj_skel(core) == OBS_CORE)


def describe(S):
    return " ".join(f"({c.NAME[c.TYPES[t][0]]},{c.TYPES[t][1]}){k:+d}" for t, k in sorted(S))


def yukawa_terms(S, h):
    """Doublet x (singlet or triplet) with H or H-dagger, colour-conjugate pair; generalises content124 to triplets."""
    f = [(c.TYPES[t][0], c.TYPES[t][1], k) for t, k in S]; terms = []
    for a in range(len(f)):
        for b in range(len(f)):
            if f[a][1] == 2 and f[b][1] in (1, 3) and ((f[a][0], f[b][0]) in ((0, 0), (1, 2), (2, 1))):
                s = f[a][2] + f[b][2]
                if s == -h: terms.append((a, b))
                elif s == h: terms.append((a, b))
    return terms


def mass_h(S, kmax):
    out = []
    for h in range(1, kmax + 1):
        cov = set()
        for a, b in yukawa_terms(S, h): cov.update((a, b))
        if len(cov) == len(S): out.append(h)
    return out


def gate0():
    configure(BASE_TYPES, 12)
    ref = {4: (186, 0), 5: (4, 2), 6: (2282, 2)}                       # review-128, output-z6_128.txt
    got = {}
    for n in (4, 5, 6):
        S = gen_sets(n); got[n] = (len(S), sum(z6(x) for x in S))
    print("Z-G0 reproduction of review-128 (sets, Z6-compatible) for n = 4, 5, 6:", got, "expected", ref, "->", "met" if got == ref else "NOT MET")
    return got == ref


def gate1():
    ok = True
    configure(BASE_TYPES + TRIPLETS, 12)
    sm = [(4, 1), (3, -4), (3, 2), (1, -3), (0, 6)]
    ok &= z6(sm) and observed_family(sm)
    ok &= not z6([(4, 1), (3, -4), (3, 2), (1, -3), (0, 7)])                # e^c moved off the lattice
    ok &= c.coef(7) == (3, 12, 9) and c.coef(6) == (0, 4, 3) and c.coef(4) == (2, 3, 6)   # (3,3), (1,3), (3,2)
    ok &= 0 not in c.vals(6) and 0 in c.vals(7)                              # real triplet at k = 0 excluded, coloured one kept
    ok &= z6([(6, 6)]) and z6([(7, 4)]) and not z6([(7, 1)])               # (1,3): k = 0 mod 6; (3,3): k = -2 mod 6
    ok &= c.skeleton_ok((7, 8)) and not c.skeleton_ok((7,))                # SU(3)^3 of (3,3) + (3bar,3) cancels; alone it does not
    print("Z-G1 planted checks (Z6 rule, triplet coefficients, real-triplet exclusion, SU(3)^3):", "met" if ok else "NOT MET")
    return ok


def run_space(name, types, kmax, sizes):
    configure(types, kmax); t0 = time.time()
    print(f"\n{name}: types {[f'({c.NAME[a]},{b})' for a, b in types]}, |k| <= {kmax}, sizes {sizes}")
    bad_total = 0
    for n in sizes:
        S = gen_sets(n); Z = sorted(x for x in S if z6(x))
        fam = [x for x in Z if observed_family(x)]; bad = [x for x in Z if not observed_family(x)]
        bad_total += len(bad)
        print(f"  n = {n}: {len(S)} primitive anomaly-free chiral sets; Z6-compatible {len(Z)}; of these the observed skeleton (+ singlets) {len(fam)}, other skeletons {len(bad)}  ({time.time() - t0:.0f} s)")
        for x in Z:
            print(f"     {'obs' if observed_family(x) else 'OTHER'}  {describe(x)}  Higgs mass for all at h = {mass_h(x, kmax)}")
    return bad_total


if __name__ == "__main__":
    assert gate0() and gate1(), "instrument gates not met: no result is read"
    res = {}
    res["S1"] = run_space("S1", BASE_TYPES, 12, (7,))
    res["S2"] = run_space("S2", BASE_TYPES, 18, (4, 5, 6))
    res["S3"] = run_space("S3", BASE_TYPES + TRIPLETS, 12, (2, 3, 4, 5, 6))
    print("\nZ6 sets with a skeleton other than the observed one, by space:", res)
    print("Z-1 (registered):", "met: every Z6-compatible set is the observed skeleton" if sum(res.values()) == 0 else "NOT met: counter-examples above")
