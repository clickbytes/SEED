"""Extend the shared-spectrum separation to the recorded splitting stress domains."""
import contextlib
from itertools import product
import io
import json
import math
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    engine = runpy.run_path(str(root / "2026-12-11-iter266/tau_102.py"))
I, dec = engine["I"], engine["dec"]
data = json.loads((root / "2026-12-11-iter261/output-rectangles.txt").read_text(encoding="utf-8-sig"))
pairs = list(product((1, -1), repeat=2))
rows = []
for item in data["rectangles"]:
    solar = I(*item["solar_eV2"])
    air = I(*item["atmospheric_eV2"])
    ratios = solar / air
    bounds = [[math.inf, -math.inf] for _ in pairs]
    n = 4096
    for k in range(n):
        x = I(ratios.lo) + (I(ratios.hi)-I(ratios.lo)) * I(k/n, (k+1)/n)
        tmp = solar / x
        scale = I(max(air.lo, tmp.lo), min(air.hi, tmp.hi))
        if scale.lo > scale.hi:
            continue
        _, higher = engine["roots"](x)
        eps = higher*x.sqrt()/6
        high_cos = ((1+x)*higher-4-25*eps.square())/(8*eps)
        assert high_cos.hi < -1
        factor = (scale / dec(".002514")).sqrt()
        for (a, b), span in zip(pairs, bounds, strict=True):
            diff = (engine["formula"](x, a)-engine["prior"]["formula"](x, b))*factor
            span[0] = min(span[0], diff.lo)
            span[1] = max(span[1], diff.hi)
    rows.append({"case": item["fit_atmospheric"], "width": item["width_convention"],
                 "differences_meV": dict(zip(map(str,pairs),bounds,strict=True)),
                 "absolute_gap_meV": min(0 if lo <= 0 <= hi else min(abs(lo),abs(hi)) for lo,hi in bounds)})
print(json.dumps(rows, indent=2))
