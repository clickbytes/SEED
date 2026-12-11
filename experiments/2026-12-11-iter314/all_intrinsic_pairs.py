"""Explore all intrinsic sign pairs at fixed phase and reactor coordinates."""
import contextlib
from io import StringIO
from itertools import product
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
with contextlib.redirect_stdout(StringIO()):
    PREVIOUS = runpy.run_path(str(ROOT / "2026-12-11-iter277" / "reflection.py"))
PRIOR = PREVIOUS["base"]["CHECK"]["INVERSE"]["SHARED"]["FIT"]["PRIOR"]
LIMITS = np.array([PRIOR["TARGET"][:3]-2*PRIOR["WIDTH"][:3],
                   PRIOR["TARGET"][:3]+2*PRIOR["WIDTH"][:3]])
REACTORS = (.02135, .02157, .0218, .022, .0222)
DELTA = 255
CP = np.exp(1j*np.deg2rad(DELTA))
PAIRS = list(product((-1, 1), repeat=2))
ATMS = np.linspace(*LIMITS[:, 1], 513)
RATIOS = np.linspace(.029, .0308, 73)
M3 = np.sqrt(.002514)*1000


def solar(a, reactor):
    a = np.asarray(a)
    b = (1-a)*reactor
    lo, hi = np.full(a.shape, .25), np.full(a.shape, .4)
    for _ in range(52):
        x = (lo+hi)/2
        val = x*a+(1-x)*b-2*np.sqrt(x*(1-x)*a*b)*CP.real
        lo, hi = np.where(val < 1/6, x, lo), np.where(val >= 1/6, x, hi)
    return (lo+hi)/2


def masses(r, a, reactor, align):
    a = np.atleast_1d(a)
    s = solar(a, reactor)
    tau3 = (1-a)*(1-reactor)
    S = r*5/6+(1-r)*tau3
    c, k = 1+r-S, 5*r/36
    l3 = 4/(c+np.sqrt(c*c-8*k)) if align == 0 else 2/S
    eps = l3*np.sqrt(r)/6
    cosine = ((1+r)*l3-4-25*eps*eps)/(8*eps)
    physical = (abs(cosine) <= 1) & (s >= LIMITS[0, 0]) & (s <= LIMITS[1, 0])
    intrinsic = np.arccos(np.clip(cosine, -1, 1))
    va, vb = np.array([0,1,-1]), np.array([1,0,2] if align == 0 else [1,2,0])
    vt2 = -np.sqrt(1-s)*np.sqrt(a)-np.sqrt(s)*np.sqrt(1-a)*np.sqrt(reactor)*CP
    result = {}
    for sign in (-1, 1):
        mat = np.outer(va,va) + (eps*np.exp(1j*sign*intrinsic))[:, None, None]*np.outer(vb,vb)
        _, eigenvectors = np.linalg.eigh(mat @ mat.conj().swapaxes(-1,-2))
        u = eigenvectors.conj()
        diagonal = np.diagonal(u.swapaxes(-1,-2) @ mat @ u, axis1=-2, axis2=-1)
        u *= np.exp(-.5j*np.angle(diagonal))[:, None, :]
        normed_ratio = (np.sqrt(s/reactor)*CP*u[:,2,1]/u[:,2,2]*np.sqrt(1-a)/vt2)**2
        signed = normed_ratio/abs(normed_ratio)*s*(1-reactor)*reactor
        mee = abs(M3*np.sqrt(r)*s*(1-reactor)*normed_ratio/abs(normed_ratio)+M3*reactor)
        result[sign] = (np.where(physical, mee, np.nan), signed)
    return result


def record(reactor, r, a, pair):
    ma, invariant_a = masses(r, a, reactor, 0)[pair[0]]
    mb, invariant_b = masses(r, a, reactor, 1)[pair[1]]
    assert abs(ma[0]-mb[0]) < 1e-8
    assert abs(invariant_a[0].real-invariant_b[0].real) < 1e-9
    scale = .002514*(3/ma[0])**2
    ra, rb = invariant_a[0].imag, invariant_b[0].imag
    return {"r": float(r), "atmospheric_sin2": a, "solar_sin2": float(solar(a, reactor)),
            "atmospheric_eV2": float(scale), "solar_eV2": float(scale*r),
            "original_mass_meV": float(ma[0]), "signed_invariants": [float(ra), float(rb)],
            "opposite_nonzero_signs": bool(ra*rb < 0)}


def scan(reactor):
    sets = {pair: {"mass_difference_min": np.inf, "mass_difference_max": -np.inf,
                   "minimum_absolute_sampled_gap": np.inf, "simultaneous_samples": 0, "crossings": []}
            for pair in PAIRS}
    for r in RATIOS:
        one, two = masses(r, ATMS, reactor, 0), masses(r, ATMS, reactor, 1)
        for pair, row in sets.items():
            diff = one[pair[0]][0]-two[pair[1]][0]
            use = diff[np.isfinite(diff)]
            row["simultaneous_samples"] += len(use)
            if len(use):
                row["mass_difference_min"] = min(row["mass_difference_min"], float(use.min()))
                row["mass_difference_max"] = max(row["mass_difference_max"], float(use.max()))
                row["minimum_absolute_sampled_gap"] = min(row["minimum_absolute_sampled_gap"], float(abs(use).min()))
            def f(a):
                return (masses(r, a, reactor, 0)[pair[0]][0]-masses(r, a, reactor, 1)[pair[1]][0])[0]
            idxs = np.flatnonzero(diff[:-1]*diff[1:] < 0)
            for i in idxs:
                root = brentq(f, ATMS[i], ATMS[i+1], xtol=1e-14)
                row["crossings"].append(record(reactor, r, root, pair))
    return {"reactor_sin2": reactor, "pairs": [{"intrinsic_signs": pair, **row}
                                               for pair, row in sets.items()]}


def main():
    rows = [scan(reactor) for reactor in REACTORS]
    control_count = 0
    prev = PREVIOUS["masses"]
    table_path = ROOT / "2026-12-11-iter258" / "nufit61_provenance.json"
    table = json.loads(table_path.read_text(encoding="utf-8-sig"))["normal_ordering_table"]
    for group in rows:
        reactor = group["reactor_sin2"]
        for pair in group["pairs"]:
            for i, hit in enumerate(pair["crossings"]):
                coords = dict(T12=hit["solar_sin2"], T13=reactor, T23=hit["atmospheric_sin2"],
                              DCP=DELTA, DMA=1000*hit["atmospheric_eV2"])
                hit["scalar_3sigma"] = {name: all(release["intervals_3sigma"][key][0] <= val <=
                      release["intervals_3sigma"][key][1] for key, val in coords.items()) for name, release in table.items()}
                if i not in (0, len(pair["crossings"])//2, len(pair["crossings"])-1):
                    continue
                prev.__globals__.update(atm=hit["atmospheric_sin2"], reactor=reactor)
                for a, sign in enumerate(pair["intrinsic_signs"]):
                    actual = prev(hit["r"], DELTA, a)[sign]
                    assert abs(actual-hit["original_mass_meV"]) < 1e-9
                    control_count += 1
    old = json.loads((ROOT / "2026-12-11-iter310" / "output-majorana-invariant.json").read_text(encoding="utf-8-sig"))
    paired_error = []
    for saved in old:
        if saved["iteration"] not in (305,309):
            continue
        group = next(row for row in rows if abs(row["reactor_sin2"]-saved["reactor_sin2"]) < 1e-12)
        plus_minus = next(pair for pair in group["pairs"] if pair["intrinsic_signs"] == (1,-1))
        crossing = next(hit for hit in plus_minus["crossings"] if abs(hit["r"]-saved["r"]) < 1e-12)
        for sample in saved["samples"]:
            value = crossing["signed_invariants"][sample["alignment"] == 120]
            paired_error.append(abs(value-sample["aligned_signed_invariant"]))
    assert len(paired_error) == 30 and max(paired_error) < 1e-10
    out = {"ratios": len(RATIOS), "atmospheric_coordinates": len(ATMS), "original_gate_limits": LIMITS.tolist(),
           "delta_deg": DELTA, "takagi_control_count": control_count, "replayed_310_witnesses": len(paired_error),
           "replayed_310_max_invariant_error": max(paired_error), "reactor_groups": rows}
    path = HERE / "output-intrinsic-pairs.json"
    path.write_text(json.dumps(out, indent=2, allow_nan=False)+"\n", encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
