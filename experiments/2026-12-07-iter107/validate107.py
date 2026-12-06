"""G1: GPU against CPU at 4 leaves on the 50 targets of iteration 10 (22 ratios + 28 pairwise relations)."""
import importlib.util, math, sys
from pathlib import Path
import numpy as np
from seed import meter
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gpumeter

spec = importlib.util.spec_from_file_location("iter10", Path(__file__).resolve().parents[1] / "2026-12-06-iter10" / "iter10.py")
it10 = importlib.util.module_from_spec(spec); spec.loader.exec_module(it10)
captured = []
it10.scan = lambda targets, label: captured.extend(targets)
it10.w1(); it10.w3()
targets = captured
print(f"targets: {len(targets)}")
NN = 4000
vals = [v for _, v, _ in targets]
nulls = [meter.make_nulls(v, NN, match_integer=True) for v in vals]
K = 4
t0 = __import__("time").time()
levels = meter.enumerate_levels(vals, K)
cpu = [meter.calibrate(v, u, levels, n_null=NN, match_integer=True) for _, v, u in targets]
t_cpu = __import__("time").time() - t0
E, t_gpu, log = gpumeter.run_gpu(vals, nulls, K, tag="val")
print(f"CPU {t_cpu:.1f} s; GPU {t_gpu:.1f} s")
print(log.strip().splitlines()[:3])
worst_err = 0.0; worst_p = 0.0; worst_cp = 0.0; bad = 0
for (name, v, u), cal, Et in zip(targets, cpu, E):
    sizes, cp = gpumeter.recombine(Et, NN)
    cs = {r.leaves: r for r in cal.sizes}
    gs = {s: (e, p) for s, e, p in sizes}
    assert set(cs) == set(gs), (name, set(cs), set(gs))
    for s, r in cs.items():
        de = abs(r.rel_error - gs[s][0]); dp = abs(r.p_chance - gs[s][1])
        worst_err = max(worst_err, de); worst_p = max(worst_p, dp)
        if de > 2e-11 or dp > 0.01: bad += 1; print("  MISMATCH", name[:40], s, r.rel_error, gs[s][0], r.p_chance, gs[s][1])
    worst_cp = max(worst_cp, abs(cal.corrected_p - cp))
print(f"\nworst |difference in best relative error| = {worst_err:.2e} (gate 2e-11); worst |difference in p| = {worst_p:.4f} (gate 0.01); worst |difference in corrected p| = {worst_cp:.4f}; mismatches: {bad}")
print("G1 met:", bad == 0)
