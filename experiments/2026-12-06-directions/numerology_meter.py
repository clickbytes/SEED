"""A numerology meter: is a formula's fit better than chance?

Methodology rule 2 says "do not fit formulas to constant values". This turns
the prohibition into a measurement.

Every expression with up to four leaves over a small grammar is enumerated.
For a target constant the best match at each size is found, and then the same
search is run on thousands of RANDOM targets near it. The fraction of random
numbers matched at least as well is an empirical p-value with the
look-elsewhere effect built in: nothing has to be assumed about how many
formulas "were tried", because the same search is rerun on the nulls.

usage:  python numerology_meter.py
"""

from __future__ import annotations

import bisect
import math
import random
import time

random.seed(20261206)

LEAVES = [(str(i), float(i)) for i in range(1, 10)] + [("pi", math.pi), ("e", math.e)]
ALPHABET = len(LEAVES) + 5            # eleven leaves, five binary operators
BITS_PER_TOKEN = math.log2(ALPHABET)
LO, HI = 1e-9, 1e12                   # range kept for intermediate values
MAX_LEAVES = 4

#: name -> (value, relative standard uncertainty). CODATA 2022.
TARGETS = {
    "1/alpha": (137.035999177, 0.000000021 / 137.035999177),
    "m_p/m_e": (1836.152673426, 0.000000032 / 1836.152673426),
}
WINDOW = 0.35                         # final level is only stored within exp(+-WINDOW) of a target


def key(v: float) -> float:
    return float("%.11g" % v)


def combine(a: float, ea: str, b: float, eb: str, symmetric: bool):
    """All values of one binary node over (a, b), both orders where it matters."""
    yield a + b, f"({ea}+{eb})"
    yield a * b, f"({ea}*{eb})"
    if a > b:
        yield a - b, f"({ea}-{eb})"
    elif b > a:
        yield b - a, f"({eb}-{ea})"
    yield a / b, f"({ea}/{eb})"
    yield b / a, f"({eb}/{ea})"
    for x, ex, y, ey in ((a, ea, b, eb), (b, eb, a, ea)):
        if x != 1.0 and abs(y * math.log(x)) < 27.0:
            yield x**y, f"({ex}^{ey})"
        if symmetric:
            break


def enumerate_levels():
    """levels[k] = list of (value, expr) first reachable with exactly k leaves."""
    seen = set()
    levels = {1: []}
    for name, value in LEAVES:
        seen.add(key(value))
        levels[1].append((value, name))

    windows = [(t * math.exp(-WINDOW), t * math.exp(WINDOW)) for t, _ in TARGETS.values()]

    for size in range(2, MAX_LEAVES + 1):
        final = size == MAX_LEAVES
        fresh = []
        for left in range(1, size // 2 + 1):
            right = size - left
            A, B = levels[left], levels[right]
            for i, (va, ea) in enumerate(A):
                start = i if left == right else 0
                for vb, eb in B[start:]:
                    for value, expr in combine(va, ea, vb, eb, symmetric=(left == right and va == vb)):
                        if not (LO < value < HI):
                            continue
                        if final and not any(lo < value < hi for lo, hi in windows):
                            continue
                        k = key(value)
                        if k in seen:
                            continue
                        seen.add(k)
                        fresh.append((value, expr))
        levels[size] = fresh
    return levels


def nearest(sorted_values: list[float], target: float) -> tuple[float, int]:
    """Smallest relative distance from target to any value, and its index."""
    i = bisect.bisect_left(sorted_values, target)
    best, where = float("inf"), -1
    for j in (i - 1, i):
        if 0 <= j < len(sorted_values):
            d = abs(sorted_values[j] - target) / target
            if d < best:
                best, where = d, j
    return best, where


def main() -> None:
    t0 = time.time()
    levels = enumerate_levels()
    print(f"grammar: leaves {' '.join(n for n, _ in LEAVES)};  operators + - * / ^")
    print(f"         {ALPHABET} symbols, {BITS_PER_TOKEN:.1f} bits per token, prefix notation")
    for size, items in levels.items():
        note = "  (only values near the targets kept)" if size == MAX_LEAVES else ""
        print(f"  {size} leaves: {len(items):>9,} new distinct values{note}")
    print(f"  enumerated in {time.time() - t0:.1f} s")

    for name, (target, rel_unc) in TARGETS.items():
        budget = math.log2(1 / rel_unc)
        print("\n" + "=" * 76)
        print(f"{name} = {target!r}   measured to {rel_unc:.1e}  ->  evidence budget {budget:.1f} bits")
        print("=" * 76)
        print(f"{'leaves':>6} {'candidates':>11}  {'best formula':<26}{'rel. error':>11}"
              f"{'bits won':>9}{'bits paid':>10}{'net':>7}{'p(chance)':>11}")

        lo, hi = target * math.exp(-WINDOW), target * math.exp(WINDOW)
        pool: list[tuple[float, str]] = []
        nulls = [target * math.exp(random.uniform(-0.2, 0.2)) for _ in range(4000)]
        real_p: list[float] = []
        null_p: list[list[float]] = []
        for size in range(1, MAX_LEAVES + 1):
            pool.extend((v, e) for v, e in levels[size] if lo < v < hi)
            pool.sort()
            values = [v for v, _ in pool]
            if not values:
                continue
            err, idx = nearest(values, target)
            null_errs = [nearest(values, x)[0] for x in nulls]
            ranked_nulls = sorted(null_errs)
            p = bisect.bisect_right(ranked_nulls, err) / len(nulls)
            real_p.append(p)
            null_p.append([bisect.bisect_right(ranked_nulls, d) / len(nulls) for d in null_errs])
            won = math.log2(1 / err) if err > 0 else float("inf")
            paid = (2 * size - 1) * BITS_PER_TOKEN
            print(f"{size:>6} {len(values):>11,}  {pool[idx][1]:<26}{err:>11.1e}"
                  f"{won:>9.1f}{paid:>10.1f}{won - paid:>+7.1f}{p:>11.3f}")
            if size == MAX_LEAVES:
                median = sorted(null_errs)[len(null_errs) // 2]
                needed = sorted(null_errs)[max(0, int(0.001 * len(null_errs)) - 1)]
                print(f"\n  a random number near {target:.0f} is matched to {median:.1e} (median) by SOME 4-leaf formula")
                print(f"  a 1-in-1000 match would need a relative error below {needed:.1e}")
                best_null = [min(column) for column in zip(*null_p)]
                corrected = sum(b <= min(real_p) for b in best_null) / len(best_null)
                print(f"  smallest p over the sizes: {min(real_p):.3f};  after correcting for picking the")
                print(f"  best size afterwards: {corrected:.3f}")
                ranked = sorted(pool, key=lambda ve: abs(ve[0] - target))[:5]
                print("  the five closest formulas -- each one a 'discovery' if looked at alone:")
                for value, expr in ranked:
                    print(f"    {expr:<28} = {value:.9f}   off by {abs(value - target) / target:.1e}")

    # the classic: Lenz (1951), m_p/m_e = 6 pi^5
    print("\n" + "=" * 76)
    target = TARGETS["m_p/m_e"][0]
    lenz = 6 * math.pi**5
    err = abs(lenz - target) / target
    print(f"Lenz 1951:  6*pi^5 = {lenz:.6f}  vs  m_p/m_e = {target:.6f}   rel. error {err:.1e}")
    print(f"  bits won {math.log2(1 / err):.1f};  bits paid for 3 leaves + 2 operators {5 * BITS_PER_TOKEN:.1f}")
    print(f"  the measurement has since reached {TARGETS['m_p/m_e'][1]:.1e}: the formula is off by "
          f"{err / TARGETS['m_p/m_e'][1]:.0e} standard uncertainties")

    # positive control: a planted target must be flagged
    print("\npositive control: target planted as (5^pi) - (e^3), four leaves, near 137")
    planted = 5 ** math.pi - math.e ** 3
    centre = TARGETS["1/alpha"][0]
    lo, hi = centre * math.exp(-WINDOW), centre * math.exp(WINDOW)
    values = sorted(v for size in levels for v, _ in levels[size] if lo < v < hi)
    err, _ = nearest(values, planted)
    nulls = [planted * math.exp(random.uniform(-0.2, 0.2)) for _ in range(4000)]
    p = sum(nearest(values, x)[0] <= err for x in nulls) / len(nulls)
    print(f"  recovered with relative error {err:.1e};  p(chance) = {p:.4f}")
    print("  -> the meter does fire when a short formula is really there.")


if __name__ == "__main__":
    main()
