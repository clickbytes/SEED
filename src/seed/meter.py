"""Numerology meter: is a formula's fit better than chance?

Every expression with up to ``max_leaves`` leaves over a small grammar is
enumerated. For a target, the best match at each size is found, and the same
search is run against random targets near it. The fraction of random numbers
matched at least as well is an empirical p-value with the look-elsewhere
effect built in, because the nulls get exactly the same search.

The meter also reports the evidence budget (bits the measurement can pay for)
and the bits a formula costs, so a formula that cannot be confirmed by the
precision available is visible as such.
"""

from __future__ import annotations

import bisect
import math
import random
from dataclasses import dataclass, field

LEAVES: tuple[tuple[str, float], ...] = tuple(
    [(str(i), float(i)) for i in range(1, 10)] + [("pi", math.pi), ("e", math.e)]
)
ALPHABET = len(LEAVES) + 5            # leaves + five binary operators
BITS_PER_TOKEN = math.log2(ALPHABET)
LO, HI = 1e-9, 1e12
NEAR_RATIONAL = 0.002                 # |target - p/q| below this (q <= MAX_Q) counts as near-rational
MAX_Q = 9
NEAR_INTEGER = 0.02                   # |target - nearest integer| below this counts as near-integer
WINDOW = 0.35                         # final level kept within exp(+-WINDOW) of a target


def _key(v: float) -> float:
    return float("%.11g" % v)


def _combine(a: float, ea: str, b: float, eb: str, symmetric: bool):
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


def enumerate_levels(targets: list[float], max_leaves: int = 4) -> dict[int, list[tuple[float, str]]]:
    """``levels[k]`` = distinct values first reachable with exactly ``k`` leaves.

    The last level is only stored near the targets, to keep memory small.
    """
    seen: set[float] = set()
    levels: dict[int, list[tuple[float, str]]] = {1: []}
    for name, value in LEAVES:
        seen.add(_key(value))
        levels[1].append((value, name))
    windows = [(t * math.exp(-WINDOW), t * math.exp(WINDOW)) for t in targets]

    for size in range(2, max_leaves + 1):
        final = size == max_leaves
        fresh: list[tuple[float, str]] = []
        for left in range(1, size // 2 + 1):
            right = size - left
            A, B = levels[left], levels[right]
            for i, (va, ea) in enumerate(A):
                start = i if left == right else 0
                for vb, eb in B[start:]:
                    for value, expr in _combine(va, ea, vb, eb, left == right and va == vb):
                        if not (LO < value < HI):
                            continue
                        if final and not any(lo < value < hi for lo, hi in windows):
                            continue
                        k = _key(value)
                        if k in seen:
                            continue
                        seen.add(k)
                        fresh.append((value, expr))
        levels[size] = fresh
    return levels


def _nearest(sorted_values: list[float], target: float) -> tuple[float, int]:
    i = bisect.bisect_left(sorted_values, target)
    best, where = float("inf"), -1
    for j in (i - 1, i):
        if 0 <= j < len(sorted_values):
            d = abs(sorted_values[j] - target) / target
            if d < best:
                best, where = d, j
    return best, where


@dataclass(frozen=True)
class SizeResult:
    leaves: int
    candidates: int
    formula: str
    rel_error: float
    bits_won: float
    bits_paid: float
    p_chance: float

    @property
    def net_bits(self) -> float:
        return self.bits_won - self.bits_paid


@dataclass
class Calibration:
    target: float
    rel_uncertainty: float
    sizes: list[SizeResult] = field(default_factory=list)
    #: smallest p over sizes, corrected for choosing the size afterwards
    corrected_p: float = 1.0
    closest: list[tuple[str, float, float]] = field(default_factory=list)
    median_null_error: float = 0.0
    error_for_1_in_1000: float = 0.0

    @property
    def budget_bits(self) -> float:
        return math.log2(1 / self.rel_uncertainty) if self.rel_uncertainty > 0 else float("inf")

    @property
    def best_p(self) -> float:
        return min((s.p_chance for s in self.sizes), default=1.0)


def make_nulls(target: float, n_null: int = 4000, seed: int = 20261206, spread: float = 0.2,
               match_integer: bool = False, match_rational: bool = False) -> list[float]:
    """The random comparison numbers of ``calibrate`` (factored out in iteration 107; behaviour unchanged)."""
    rng = random.Random(seed)
    nulls = [target * math.exp(rng.uniform(-spread, spread)) for _ in range(n_null)]
    nearest = round(target)
    if match_integer and nearest >= 1 and abs(target - nearest) < NEAR_INTEGER:
        offset = target - nearest               # absolute distance from the integer, kept in the nulls
        nulls = []
        for _ in range(n_null):
            k = max(1, round(nearest * math.exp(rng.uniform(-spread, spread))))
            nulls.append(k + offset)
    if match_rational:
        for q in range(1, MAX_Q + 1):
            p_num = round(target * q)
            if p_num >= 1 and abs(target - p_num / q) < NEAR_RATIONAL:
                offset = target - p_num / q
                nulls = []
                for _ in range(n_null):
                    x = target * math.exp(rng.uniform(-spread, spread))
                    nulls.append(max(1, round(x * q)) / q + offset)
                break
    return nulls


def calibrate(
    target: float,
    rel_uncertainty: float,
    levels: dict[int, list[tuple[float, str]]],
    n_null: int = 4000,
    seed: int = 20261206,
    spread: float = 0.2,
    match_integer: bool = False,
    match_rational: bool = False,
) -> Calibration:
    """Best formula per size, and how often chance does as well.

    ``match_integer``: if the target lies within ``NEAR_INTEGER`` (absolute) of an
    integer, each null target is built at the same absolute distance from a random
    nearby integer, so near-integer targets are compared with near-integer junk
    (iteration 9 found the plain null optimistic for them). The first version of
    this option used a relative 5% criterion that every target above ~20
    satisfied; erratum in iteration 11.
    """
    cal = Calibration(target, rel_uncertainty)
    lo, hi = target * math.exp(-WINDOW), target * math.exp(WINDOW)
    nulls = make_nulls(target, n_null, seed, spread, match_integer, match_rational)
    pool: list[tuple[float, str]] = []
    null_p: list[list[float]] = []
    max_leaves = max(levels)

    for size in range(1, max_leaves + 1):
        pool.extend((v, e) for v, e in levels[size] if lo < v < hi)
        pool.sort()
        values = [v for v, _ in pool]
        if not values:
            continue
        err, idx = _nearest(values, target)
        null_errs = [_nearest(values, x)[0] for x in nulls]
        ranked = sorted(null_errs)
        p = bisect.bisect_right(ranked, err) / n_null
        null_p.append([bisect.bisect_right(ranked, d) / n_null for d in null_errs])
        cal.sizes.append(SizeResult(
            size, len(values), pool[idx][1], err,
            math.log2(1 / err) if err > 0 else float("inf"),
            (2 * size - 1) * BITS_PER_TOKEN, p,
        ))
        if size == max_leaves:
            cal.median_null_error = ranked[len(ranked) // 2]
            cal.error_for_1_in_1000 = ranked[max(0, int(0.001 * n_null) - 1)]
            top = sorted(pool, key=lambda ve: abs(ve[0] - target))[:5]
            cal.closest = [(e, v, abs(v - target) / target) for v, e in top]

    if null_p:
        best_null = [min(col) for col in zip(*null_p)]
        cal.corrected_p = sum(b <= cal.best_p for b in best_null) / len(best_null)
    return cal
