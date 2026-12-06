"""One-variable law search with a chance null: ``y_n ~ C * f(n)``.

The multi-point sibling of :mod:`seed.meter`. A grammar over ``n`` and small
integers is enumerated *as vectors over a grid of n*; each distinct shape
(up to a constant factor) is kept once. For data ``y`` the best shape is the
one whose ratio ``y / f`` is most constant (``scale`` mode) or whose affine
fit ``A + B f`` leaves the smallest relative residual (``affine`` mode).

Chance calibration: the same search is run on nulls built by jittering ``y``
by a large random factor. ``p`` is the fraction of nulls fitted at least as
well. It is a measurement of how easily *this grammar* fits junk of the same
size, not a universal significance.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

OPS = ("+", "-", "*", "/", "^")
LO, HI = 1e-9, 1e12


@dataclass
class Space:
    """All distinct shapes with up to ``max_leaves`` leaves over a grid."""

    grid: np.ndarray
    leaves: tuple
    max_leaves: int
    values: np.ndarray = field(default=None, repr=False)      # (M, P)
    leaf_count: np.ndarray = field(default=None, repr=False)  # (M,)
    _prov: list = field(default_factory=list, repr=False)     # per row: (op, i, j) or leaf label

    @property
    def size(self) -> int:
        return len(self.values)

    def expr(self, row: int) -> str:
        p = self._prov[row]
        if isinstance(p, str):
            return p
        op, i, j = p
        a, b = self.expr(i), self.expr(j)
        return f"({a}{op}{b})" if op in "+-*/^" else f"({b}{op}{a})"


def _key(rows: np.ndarray) -> np.ndarray:
    base = rows[:, :1]
    with np.errstate(all="ignore"):
        return np.round(rows / base, 9)


def build(grid, leaves=("n", 1, 2, 3, 4), max_leaves: int = 5) -> Space:
    grid = np.asarray(grid, dtype=float)
    P = len(grid)
    seen: set[bytes] = set()
    vals: list[np.ndarray] = []
    prov: list = []
    counts: list[int] = []
    by_level: dict[int, list[int]] = {}

    def add_batch(level: int, cand: np.ndarray, meta) -> None:
        ok = np.isfinite(cand).all(axis=1)
        ok &= (np.abs(cand) > LO).all(axis=1) & (np.abs(cand) < HI).all(axis=1)
        ok &= ~np.isclose(cand.std(axis=1), 0.0, atol=1e-12 * np.abs(cand).max(axis=1, initial=1.0))
        idx = np.flatnonzero(ok)
        if idx.size == 0:
            return
        keys = _key(cand[idx])
        for k, row in zip(idx, keys):
            b = row.tobytes()
            if b in seen:
                continue
            seen.add(b)
            vals.append(cand[k])
            prov.append(meta(k))
            counts.append(level)
            by_level.setdefault(level, []).append(len(vals) - 1)

    # leaves; constants are kept even though constant vectors are dropped as
    # *shapes*, because they are needed as operands.
    leaf_rows, leaf_names = [], []
    for leaf in leaves:
        leaf_rows.append(grid.copy() if leaf == "n" else np.full(P, float(leaf)))
        leaf_names.append(str(leaf))
    operands: dict[int, list[tuple[np.ndarray, str]]] = {1: list(zip(leaf_rows, leaf_names))}
    # operand pools hold (vector, expression) for every distinct value at each size,
    # including constants, so formulas like 1/4 can be built.
    pool_vals: dict[int, np.ndarray] = {1: np.array(leaf_rows)}
    pool_expr: dict[int, list[str]] = {1: list(leaf_names)}
    pool_seen: set[bytes] = {np.round(r, 9).tobytes() for r in leaf_rows}
    for r, name in zip(leaf_rows, leaf_names):
        if r.std() > 0:
            vals.append(r); prov.append(name); counts.append(1)
            seen.add(_key(r[None, :])[0].tobytes())

    for size in range(2, max_leaves + 1):
        new_vals, new_expr = [], []
        for l in range(1, size // 2 + 1):
            r = size - l
            A, B = pool_vals[l], pool_vals[r]
            ea, eb = pool_expr[l], pool_expr[r]
            with np.errstate(all="ignore"):
                results = [
                    (A[:, None, :] + B[None, :, :], "+", False),
                    (A[:, None, :] * B[None, :, :], "*", False),
                    (A[:, None, :] - B[None, :, :], "-", False),
                    (B[None, :, :] - A[:, None, :], "-", True),
                    (A[:, None, :] / B[None, :, :], "/", False),
                    (B[None, :, :] / A[:, None, :], "/", True),
                    (np.where(A[:, None, :] > 0, A[:, None, :] ** B[None, :, :], np.nan), "^", False),
                    (np.where(B[None, :, :] > 0, B[None, :, :] ** A[:, None, :], np.nan), "^", True),
                ]
            for arr, op, swap in results:
                flat = arr.reshape(-1, P)
                ok = np.isfinite(flat).all(axis=1)
                ok &= (np.abs(flat) > LO).all(axis=1) & (np.abs(flat) < HI).all(axis=1)
                idx = np.flatnonzero(ok)
                if idx.size == 0:
                    continue
                keys = np.round(flat[idx] / flat[idx][:, :1], 9)
                nb = B.shape[0]
                for k, row, key in zip(idx, flat[idx], keys):
                    b = key.tobytes()
                    vb = np.round(row, 9).tobytes()
                    if vb in pool_seen:
                        continue
                    pool_seen.add(vb)
                    i, j = divmod(int(k), nb)
                    x, y = (eb[j], ea[i]) if swap else (ea[i], eb[j])
                    e = f"({x}{op}{y})"
                    new_vals.append(row)
                    new_expr.append(e)
                    if row.std() > 1e-12 * np.abs(row).max() and b not in seen:
                        seen.add(b)
                        vals.append(row); prov.append(e); counts.append(size)
        pool_vals[size] = np.array(new_vals) if new_vals else np.empty((0, P))
        pool_expr[size] = new_expr
    # carry only the shapes into the search matrix
    sp = Space(grid=grid, leaves=tuple(leaves), max_leaves=max_leaves)
    sp.values = np.array(vals)
    sp.leaf_count = np.array(counts)
    sp._prov = prov
    return sp


def _errors(space: Space, y: np.ndarray, mode: str) -> np.ndarray:
    F = space.values
    y = np.asarray(y, dtype=float)
    with np.errstate(all="ignore"):
        if mode == "scale":
            r = y[None, :] / F
            m = r.mean(axis=1, keepdims=True)
            err = np.abs(r / m - 1).max(axis=1)
            err[(m[:, 0] <= 0)] = np.inf
        elif mode == "affine":
            fm = F.mean(axis=1, keepdims=True)
            ym = y.mean()
            fc, yc = F - fm, y[None, :] - ym
            var = (fc * fc).sum(axis=1)
            B = (fc * yc).sum(axis=1) / var
            resid = yc - B[:, None] * fc
            err = np.abs(resid / y[None, :]).max(axis=1)
            err[var <= 0] = np.inf
        elif mode == "mdl":
            # description length in bits: P log2(rms relative residual) + 4 bits per token (2L - 1 tokens)
            r = y[None, :] / F
            m = r.mean(axis=1, keepdims=True)
            rms = np.sqrt(np.mean((r / m - 1) ** 2, axis=1))
            err = len(y) * np.log2(np.maximum(rms, 1e-12)) + 4.0 * (2 * space.leaf_count - 1)
            err[(m[:, 0] <= 0)] = np.inf
        else:
            raise ValueError(mode)
    err[~np.isfinite(err)] = np.inf
    return err


@dataclass
class FitResult:
    expr: str
    error: float
    leaves: int
    p_chance: float
    shapes: int
    mode: str
    runner_ups: list[tuple[str, float]]
    row: int = -1


def _is_monotone(y: np.ndarray) -> int:
    d = np.diff(y)
    if (d > 0).all():
        return 1
    if (d < 0).all():
        return -1
    return 0


def search(space: Space, y, mode: str = "scale", n_null: int = 200, jitter: float = 0.5,
           seed: int = 20261206, top: int = 4, null: str = "jitter") -> FitResult:
    """``mode="mdl"`` ranks by description length in bits (lower is better; ``error`` then holds bits).

    ``null="jitter"``: multiply ``y`` by random factors (breaks smoothness).

    ``null="matched"``: if ``y`` is monotone, draw random *monotone* sequences
    log-uniform over the same range, so smooth data is compared with smooth
    junk; otherwise falls back to jitter. The jitter null is too easy for
    smooth data (iteration 1, probe P3).
    """
    y = np.asarray(y, dtype=float)
    err = _errors(space, y, mode)
    order = np.argsort(err)
    best = int(order[0])
    rng = np.random.default_rng(seed)
    direction = _is_monotone(y) if null == "matched" else 0
    wins = 0
    for _ in range(n_null):
        if direction:
            lo, hi = np.log(np.abs(y).min()), np.log(np.abs(y).max())
            draw = np.sort(rng.uniform(lo, hi, size=y.shape))
            draw[0], draw[-1] = lo, hi
            fake = np.exp(draw if direction > 0 else draw[::-1]) * np.sign(y[0])
        else:
            fake = y * np.exp(rng.uniform(-jitter, jitter, size=y.shape))
        if _errors(space, fake, mode).min() <= err[best]:
            wins += 1
    return FitResult(
        expr=space.expr(best), error=float(err[best]), leaves=int(space.leaf_count[best]),
        p_chance=(wins + 1) / (n_null + 1), shapes=space.size, mode=mode,
        runner_ups=[(space.expr(int(i)), float(err[i])) for i in order[1:top + 1]], row=best,
    )


def same_shape(space: Space, row: int, vector) -> bool:
    v = np.asarray(vector, dtype=float)
    a = space.values[row]
    return bool(np.allclose(a / a[0], v / v[0], rtol=1e-6))
