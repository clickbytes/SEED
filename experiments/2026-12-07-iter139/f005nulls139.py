"""Iteration 139 (plan: docs/iterations/iter-139.md): the F005 nulls at 5,000 draws.

Each original script is executed unchanged except for (1) the number of null draws and (2) one appended statement
after each null array that records (label, observed, null). The QUDT transfer of iteration 122 (row 155) is
recomputed from the battery's own functions. Gates: F-G0 (observed equals the original output) and F-G1 (the new
null mean agrees with the original one). Run: python -I experiments/2026-12-07-iter139/f005nulls139.py
"""
from __future__ import annotations

import contextlib
import io
import math
import multiprocessing as mp
import random
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
N = 5000
STRICT_LOG = 0.05 / 178
TABLE = 0.0024

REC = "_REC.append(({label}, {obs}, [float(v) for v in {null}])); "
SPECS = {
    "093": ("experiments/2026-12-06-iter47/iter47.py", 200, [
        ("range(200)", f"range({N})", 2),
        ("    lo, hi = np.percentile(null, [2.5, 97.5])\n",
         "    " + REC.format(label="('uniform', 'popularity')[len(_REC) // 2] + (' (b)' if drop else ' (a)')", obs="real", null="null")
         + "lo, hi = np.percentile(null, [2.5, 97.5])\n", 2)]),
    "094": ("experiments/2026-12-06-iter48/iter48.py", 100, [
        ("range(100)", f"range({N})", 2),
        ("saved = np.array(saved)\n", "saved = np.array(saved); " + REC.format(label="'reading (a)'", obs="real0 - real1", null="saved") + "\n", 1),
        ("sv = np.array(sv); lo, hi", REC.format(label="'reading (b)'", obs="r0 - r1", null="sv") + "sv = np.array(sv); lo, hi", 1)]),
    "095": ("experiments/2026-12-06-iter49/iter49.py", 100, [
        ("range(100)", f"range({N})", 1),
        ("    sv = np.array(sv); lo, hi", "    " + REC.format(label="label", obs="b0 - b1", null="sv") + "sv = np.array(sv); lo, hi", 1)]),
    "100": ("experiments/2026-12-06-iter54/iter54.py", 100, [
        ("range(100)", f"range({N})", 2),
        ("null = np.array(null)\n", "null = np.array(null); " + REC.format(label="'100a shape-level saving'", obs="saved", null="null") + "\n", 1),
        ("real_tr = apply(list(eq20), ent)\n", "real_tr = apply(list(eq20), ent)\n", 1)]),
    "101": ("experiments/2026-12-06-iter55/iter55.py", 100, [
        ("range(100)", f"range({N})", 1),
        ("    hi = np.percentile(nulls, 97.5)\n", "    " + REC.format(label="label", obs="real", null="nulls") + "hi = np.percentile(nulls, 97.5)\n", 1)]),
    "108": ("experiments/2026-12-06-iter64/iter64.py", 60, [
        ("range(60)", f"range({N})", 1),
        ("    sv = np.array(sv)\n", "    sv = np.array(sv); " + REC.format(label="label.split(':')[0].split(' (')[0]", obs="r0 - r1", null="sv") + "\n", 1)]),
}

# original observed values and null means (from the output files in each experiment folder; rounding as printed)
ORIG = {
    "uniform (a)": (0.356, 0.135, 0.0005), "uniform (b)": (0.263, 0.090, 0.0005),
    "popularity (a)": (0.356, 0.182, 0.0005), "popularity (b)": (0.263, 0.115, 0.0005),
    "reading (a)": (1736, 432, 0.5), "reading (b)": (826, 4, 0.5),
    "all 100": (826, 4, 0.5), "(A) template representatives": (472, 7, 0.5), "(B) A without subsumed formulas": (355, 8, 0.5),
    "100a shape-level saving": (261, 107, 0.5), "100b transfer to the 20 bonus formulas": (24, 1.8, 0.05),
    "whole own corpus": (190, 68.7, 0.05), "held-out half": (49, 28.0, 0.05),
    "step 0": (826, 5, 0.5), "step 1": (460, 6, 0.5), "step 2": (242, 7, 0.5), "step 3": (186, 8, 0.5),
    "step 4": (142, 8, 0.5), "step 5": (105, 10, 0.5), "step 6": (74, 9, 0.5),
    "155 QUDT transfer (gated)": (322, 87.4, 0.05),
}
GATED = {"popularity (a)", "popularity (b)", "reading (b)", "all 100", "(A) template representatives",
         "(B) A without subsumed formulas", "100a shape-level saving", "100b transfer to the 20 bonus formulas",
         "held-out half", "step 0", "155 QUDT transfer (gated)"}


def run_script(key):
    path, n0, subs = SPECS[key]
    src = (ROOT / path).read_text(encoding="utf-8")
    for old, new, count in subs:
        assert src.count(old) == count, (key, old, src.count(old))
        src = src.replace(old, new)
    ns = {"__name__": "__main__", "__file__": str(ROOT / path), "_REC": []}
    t0 = time.time()
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(src, str(ROOT / path), "exec"), ns)
    rec = list(ns["_REC"])
    if key == "100":
        rec.append(("100b transfer to the 20 bonus formulas", ns["real_tr"], [float(v) for v in ns["nt"]]))
    return key, n0, rec, time.time() - t0


def run_155():
    sys.path.insert(0, str(ROOT / "experiments/2026-12-07-iter122"))
    t0 = time.time()
    with contextlib.redirect_stdout(io.StringIO()):
        import battery122 as b
        parsed, _ = b.qudt_lists()
        eq100 = [b.tree(e["expr"]) for e in b.feynman.load()]
        ent, _ = b.learn(eq100)
        trees = [b.tree(r.rhs) for r in parsed]
        rng = random.Random(b.SEED)
        real = b.apply(list(trees), ent)
        null = [b.apply(b.shuffle_ops(trees, rng), ent) for _ in range(N)]
    return "155", 100, [("155 QUDT transfer (gated)", real, [float(v) for v in null])], time.time() - t0


def job(key):
    return run_155() if key == "155" else run_script(key)


if __name__ == "__main__":
    keys = list(SPECS) + ["155"]
    with mp.Pool(len(keys)) as pool:
        results = pool.map(job, keys)
    print(f"N = {N} draws per null; strict level over the log 0.05/178 = {STRICT_LOG:.5f}; table-wide Bonferroni {TABLE}")
    print("label | row | observed (original) | new null mean (original) | sd | max | draws >= observed | p | F-G0 | F-G1 | level")
    allgated = []
    for key, n0, rec, secs in results:
        for label, obs, null in rec:
            null = np.array(null)
            o_obs, o_mean, rnd = ORIG[label]
            g0 = abs(obs - o_obs) <= rnd
            tol = 3 * null.std() * math.sqrt(1 / n0 + 1 / len(null)) + rnd
            g1 = abs(null.mean() - o_mean) <= tol
            k = int((null >= obs).sum())
            p = (1 + k) / (len(null) + 1)
            level = "passes the log-wide level" if p <= STRICT_LOG else ("passes the table-wide level" if p <= TABLE else ("below 0.025" if p <= 0.025 else "ABOVE 0.025"))
            gated = label in GATED
            if gated:
                allgated.append((label, p, g0 and g1))
            print(f"{label}{' [gated]' if gated else ''} | {key} | {obs:.4g} ({o_obs}) | {null.mean():.4g} ({o_mean}) | {null.std():.3g} | {null.max():.4g} | {k} | {p:.5f} | {'met' if g0 else 'NOT MET'} | {'met' if g1 else 'NOT MET'} | {level}")
        print(f"   ({key}: {len(rec)} statistics, {secs / 60:.1f} min)")
    ok = [a for a in allgated if a[2]]
    print(f"\ngated statistics: {len(allgated)}; gates F-G0 and F-G1 met for {len(ok)}; at or below the log-wide level: {sum(p <= STRICT_LOG for _, p, g in ok)}")
    print("not at the log-wide level: " + (", ".join(f"{l} (p = {p:.5f})" for l, p, g in ok if p > STRICT_LOG) or "none"))
