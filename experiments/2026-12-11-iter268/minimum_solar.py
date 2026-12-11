"""Outward lower bounds on the solar splitting for a given mass target."""
import contextlib
import io
import json
import math
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    engine = runpy.run_path(str(ROOT / "2026-12-11-iter252/enclose.py"))
I, dec, formula = (engine[key] for key in ("I", "dec", "formula"))
settings = [("IC23", ".002503", ".002547"), ("IC24", ".002491", ".002532")]
results = []
n = 16384
for label, lo, hi in settings:
    minimum = math.inf
    kept = 0
    for k in range(n):
        bounds = I((I(290*n+18*k)/(10000*n)).lo,
                   (I(290*n+18*(k+1))/(10000*n)).hi)
        mass = formula(bounds, 1)
        required = dec(".002514")*(dec("2.999")/mass).square()
        if required.lo > dec(hi).hi:
            continue
        scale_lower = max(required.lo, dec(lo).lo)
        minimum = min(minimum, (bounds*I(scale_lower)).lo)
        kept += 1
    assert 0 < minimum < 7.76191395443e-5
    error_units = (I(minimum)-dec("0.000075"))/dec("0.0000012")
    results.append({"case": label, "retained_ratio_cells": kept,
                    "necessary_solar_floor_eV2": minimum,
                    "floor_in_solar_quoted_error_units": error_units.lo})
print(json.dumps({"cells_per_case": n, "results": results}, indent=2))
