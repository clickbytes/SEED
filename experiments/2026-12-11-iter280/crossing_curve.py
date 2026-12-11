"""Fit the kinematic crossing curve and project published marginal cuts."""
import contextlib
import io
import json
from pathlib import Path
import runpy

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(ROOT / "2026-12-11-iter277/reflection.py"))
diff, masses, solar_angle = (prior[k] for k in ("difference", "masses", "solar_angle"))
center_altitude, center_reactor = prior["atm"], prior["reactor"]
s0 = .002514


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name)
                      .read_text(encoding="utf-8-sig"))


tables = read(258, "nufit61_provenance.json")["normal_ordering_table"]
rectangles = read(261, "output-rectangles.txt")["rectangles"]


def point(r):
    lo, hi = 250., 260.
    flo = diff(r, lo, 1, -1)
    if flo*diff(r, hi, 1, -1) >= 0:
        return None
    for _ in range(34):
        middle = (lo+hi)/2
        if diff(r, middle, 1, -1)*flo > 0:
            lo = middle
        else:
            hi = middle
    delta = (lo+hi)/2
    solar = solar_angle(delta)
    ma, mb = masses(r, delta, 0)[1], masses(r, delta, 1)[-1]
    np.testing.assert_allclose(ma, mb, atol=1e-9, rtol=0)
    return {"r": float(r), "delta_deg": delta, "solar_sin2": float(solar),
            "mass_meV": (ma+mb)/2, "mass_difference_meV": ma-mb}


def marginal_angles(p, table):
    bounds = table["intervals_3sigma"]
    phase = p["delta_deg"]
    phase_ok = any(bounds["DCP"][0] <= phase+shift <= bounds["DCP"][1] for shift in (-360, 0, 360))
    return bool(phase_ok and bounds["T12"][0] <= p["solar_sin2"] <= bounds["T12"][1]
                and bounds["T13"][0] <= center_reactor <= bounds["T13"][1]
                and bounds["T23"][0] <= center_altitude <= bounds["T23"][1])


def compatibility(p, rect):
    r, m = p["r"], p["mass_meV"]
    alo, ahi = rect["atmospheric_eV2"]
    slo, shi = rect["solar_eV2"]
    allowed_lo, allowed_hi = max(alo, slo/r), min(ahi, shi/r)
    lo, hi = max(allowed_lo, s0*(2.999/m)**2), min(allowed_hi, s0*(3.001/m)**2)
    angles_pass = marginal_angles(p, tables[rect["fit_atmospheric"]])
    out = {"angles_pass_NuFIT_marginal_3sig": angles_pass, "physical_splittings_exist": allowed_lo <= allowed_hi,
           "mass_window_exists": lo <= hi and angles_pass}
    if lo <= hi and angles_pass:
        exact = s0*(3/m)**2
        representative = min(max(exact, lo), hi)
        out.update({"overlap_atmospheric_eV2": [lo, hi], "representative_atmospheric_eV2": representative,
                    "representative_solar_eV2": representative*r,
                    "representative_mass_meV": m*np.sqrt(representative/s0),
                    "exact_3_meV_exists": lo <= exact <= hi})
    return out


def summary(domain, rect=None):
    rows = []
    for r in np.linspace(*domain, 101):
        p = point(r)
        if p is None:
            continue
        if rect is not None:
            p.update(compatibility(p, rect))
        rows.append(p)
    passing = [p for p in rows if p.get("mass_window_exists")]
    return {"ratio_domain": domain, "sample_hits": len(rows),
            "sampled_phase_range_deg": [min(p["delta_deg"] for p in rows), max(p["delta_deg"] for p in rows)],
            "sampled_solar_sin2_range": [min(p["solar_sin2"] for p in rows), max(p["solar_sin2"] for p in rows)],
            "sampled_mass_at_s0_meV": [min(p["mass_meV"] for p in rows), max(p["mass_meV"] for p in rows)],
            "window_and_marginal_angle_hits": len(passing) if rect is not None else None,
            "exact_mass_and_marginal_angle_hits": sum(p["exact_3_meV_exists"] for p in passing) if rect is not None else None,
            "first_and_last_passing_ratio": [passing[0]["r"], passing[-1]["r"]] if passing else None,
            "rows": rows}


center = read(277, "output-reflection.txt")["central_mass_crossing"]["r"]
control = point(center)
assert abs(control["mass_meV"]-3.) < 1e-9
slopes = []
for h in (1e-6, 5e-7, 2.5e-7):
    lo, hi = point(center-h), point(center+h)
    slopes.append({"h": h, **{key+"_per_delta_ratio_0p001": .001*(hi[key]-lo[key])/(2*h)
                              for key in ("delta_deg", "mass_meV", "solar_sin2")}})
rect_results = [{"fit": rect["fit_atmospheric"], "width": rect["width_convention"],
                 "exact_277_control": compatibility(control, rect), **summary(rect["ratio_full"], rect)}
                for rect in rectangles]
print(json.dumps({"control": control, "slopes": slopes, "original_ratio": summary([.029, .0308]),
                  "physical_rectangles": rect_results}, indent=2))
