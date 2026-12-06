"""G2 on 50 targets at K = 5 and 6, with the registered match rule."""
import importlib.util, math, sys, time, json
from pathlib import Path
import numpy as np
from seed import meter
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gpumeter
K = int(sys.argv[1]); NT_LIMIT = int(sys.argv[2]) if len(sys.argv) > 2 else 999
spec = importlib.util.spec_from_file_location("iter10", Path(__file__).resolve().parents[1] / "2026-12-06-iter10" / "iter10.py")
it10 = importlib.util.module_from_spec(spec); spec.loader.exec_module(it10)
captured = []
it10.scan = lambda targets, label: captured.extend(targets)
it10.w1(); it10.w3()
targets = captured[:NT_LIMIT]
NN = 4000
vals = [v for _, v, _ in targets]
nulls = [meter.make_nulls(v, NN, match_integer=True) for v in vals]
E, t, log = gpumeter.run_gpu(vals, nulls, K, tag=f"k{K}")
print(f"K = {K}: GPU time {t:.1f} s")
print("\n".join(l for l in log.strip().splitlines() if l.startswith("level")))
rows = []
print(f"\n{'target':<44}{'u':>8}  " + "  ".join(f"{'err@'+str(s):>9}" for s in range(1, K + 1)) + f"{'sigma@K':>9}{'p corr':>8}")
n3 = n3p = 0
for (name, v, u), Et in zip(targets, E):
    sizes, cp = gpumeter.recombine(Et, NN)
    errs = {s: e for s, e, p in sizes}
    eK = errs.get(K, float("inf")); sig = eK / u
    m3 = sig <= 3; n3 += m3; n3p += (m3 and cp < 0.01)
    rows.append((name, v, u, errs, sig, cp))
    print(f"{name[:43]:<44}{u:>8.1e}  " + "  ".join(f"{errs.get(s, float('nan')):>9.1e}" for s in range(1, K + 1)) + f"{sig:>9.1e}{cp:>8.3f}{'  <= 3 sigma' if m3 else ''}")
print(f"\nwithin 3 sigma at <= {K} leaves: {n3} of {len(targets)}; of these with corrected p < 0.01: {n3p}")
json.dump([(n, v, u, {str(k): e for k, e in er.items()}, s, c) for n, v, u, er, s, c in rows], open(f"results-k{K}.json", "w"))
