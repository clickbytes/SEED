"""Python side of the CUDA meter: build targets and nulls, run meter_gpu.exe, recombine into calibrate's numbers."""
from __future__ import annotations
import bisect, math, subprocess, struct, sys, time
from pathlib import Path
import numpy as np
from seed import meter

HERE = Path(__file__).resolve().parent
EXE = HERE / "meter_gpu.exe"

def run_gpu(targets, nulls, K, W=meter.WINDOW, tag="run", cap_millions=120):
    nT = len(targets); nq = len(nulls[0]) if nulls else 0
    with open(HERE / f"in-{tag}.bin", "wb") as f:
        f.write(struct.pack("<4i", nT, nq, K, 0)); f.write(struct.pack("<d", W))
        f.write(np.asarray(targets, dtype="<f8").tobytes())
        if nq: f.write(np.asarray(nulls, dtype="<f8").tobytes())
    t = time.time()
    r = subprocess.run([str(EXE), str(HERE / f"in-{tag}.bin"), str(HERE / f"out-{tag}.bin"), str(cap_millions)], capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr[-800:])
    E = np.fromfile(HERE / f"out-{tag}.bin", dtype="<f8").reshape(nT, K, nq + 1)
    return E, time.time() - t, r.stderr

def recombine(E_t, n_null):
    """E_t: [K][nq+1] per-level nearest errors for one target -> calibrate-style per-size results."""
    K = E_t.shape[0]
    cum = np.minimum.accumulate(E_t, axis=0)
    sizes, null_p = [], []
    for s in range(K):
        if not np.isfinite(cum[s]).any() or not np.isfinite(cum[s, 0]):
            continue
        err = cum[s, 0]; nerr = cum[s, 1:]
        ranked = np.sort(nerr)
        p = bisect.bisect_right(ranked.tolist(), err) / n_null
        null_p.append(np.searchsorted(ranked, nerr, side="right") / n_null)
        sizes.append((s + 1, err, p))
    best_p = min((p for _, _, p in sizes), default=1.0)
    best_null = np.min(np.array(null_p), axis=0) if null_p else np.ones(n_null)
    corrected = float(np.mean(best_null <= best_p))
    return sizes, corrected
