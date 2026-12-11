"""Vary the two physical splittings and replay the dimensionless controls."""
import contextlib
import io
import json
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(ROOT / "2026-12-11-iter252/enclose.py"))
I, dec, down, up = (prior[k] for k in ("I", "dec", "down", "up"))
formula = prior["formula"]
audit = prior["audit"]


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name)
                      .read_text(encoding="utf-8-sig"))


def bounds(x):
    return [x.lo, x.hi]


def rectangle(record, level):
    solar_center, solar_err = dec(".0000750"), dec(".0000012")*level
    solar = I((solar_center-solar_err).lo, (solar_center+solar_err).hi)
    if level == 1:
        atm_center = dec(str(record["DMA_best_fit"]))/1000
        err_lo, err_hi = (dec(str(err))/1000 for err in record["DMA_errors_1sigma_minus_plus"])
        atm = I((atm_center-err_lo).lo, (atm_center+err_hi).hi)
    else:
        lower, upper = [dec(str(value))/1000 for value in record["intervals_3sigma"]["DMA"]]
        atm = I(lower.lo, upper.hi)
    return solar, atm


def enclose(ratio, atmosphere, sign, cells=4096, solar=None):
    # Split the outward ratio interval and cover it with closed, contiguous cells.
    edges = np.linspace(ratio.lo, ratio.hi, cells+1)
    assert edges[0] == ratio.lo and edges[-1] == ratio.hi
    lower, upper = np.inf, -np.inf
    for a, b in zip(edges[:-1], edges[1:]):
        r = I(down(float(a)), up(float(b)))
        scale = atmosphere
        if solar is not None:
            allowed = solar/r
            scale = I(max(allowed.lo, atmosphere.lo), min(allowed.hi, atmosphere.hi))
            if scale.lo > scale.hi:
                continue
        evaluated = formula(r, sign)*(scale/dec(".002514")).sqrt()
        lower, upper = min(lower, evaluated.lo), max(upper, evaluated.hi)
    return [lower, upper]


op = [3, 4.5, 1/6]
target = 3.
cases = []
for row in read(242, "output-mismatch.txt")["trials"]:
    if row["direction"] or not row["verified_angles_and_gate"]:
        continue
    point = np.array(row["physical"])
    left = audit["INV"]["up_rotation"](row["signs"])
    obs = audit["observe"](point[None, :], left, 1, op, 0.)
    ind = audit["forward_gate_and_determinant"](point, left, 1, op, row["signs"], 0.)
    mass, r = obs["mee_meV"], point[5]
    atmosphere = .002514*(target/mass)**2
    solar = atmosphere*r
    a, b = np.array([0, 1, -1]), np.array([1, 2, 0])
    model = np.outer(a, a)+obs["epsilon"]*np.exp(1j*point[6])*np.outer(b, b)
    _, s, _ = audit["takagi_by_hermitian_eigensystem"](model)
    U, _, diag = audit["takagi_by_hermitian_eigensystem"](model*np.sqrt(atmosphere)/s[-1])
    charged = audit["SHARED"]["blocks"](point[None, :], op, np.zeros(1))[2][0]
    charged_u = np.eye(3, dtype=complex)
    charged_u[:2, :2] = audit["sorted_left"](charged)[:, ::-1]
    pmns = charged_u.conj().T@U
    m_scaled = abs(pmns[0, 1]**2*abs(diag[1, 1])+pmns[0, 2]**2*abs(diag[2, 2]))*1000
    measured = abs(np.diag(diag))**2
    np.testing.assert_allclose(measured[1:]-measured[0], [solar, atmosphere], rtol=0, atol=1e-14)
    assert abs(m_scaled-target) < 1e-10
    gate = ind["independent_gate"]
    assert gate <= 1 and point[2] <= 2 and .029 <= r <= .0308
    cases.append({"source": row["anchor"], "signs": row["signs"], "solar_eV2": float(solar),
                  "atmospheric_eV2": float(atmosphere), "dimensionless_ratio": float(r),
                  "dimensionless_gate": gate, "scaled_takagi_meV": float(m_scaled)})


results = []
for fit, record in read(258, "nufit61_provenance.json")["normal_ordering_table"].items():
    for level in (1, 3):
        solar, atmosphere = rectangle(record, level)
        ratio = solar/atmosphere
        intersection = I(max(ratio.lo, dec(".029").lo), min(ratio.hi, dec(".0308").hi))
        inside = [case["source"] for case in cases if
                  solar.lo <= case["solar_eV2"] <= solar.hi and atmosphere.lo <= case["atmospheric_eV2"] <= atmosphere.hi]
        results.append({"fit_atmospheric": fit, "width_convention": level, "solar_eV2": bounds(solar),
                        "atmospheric_eV2": bounds(atmosphere), "ratio_full": bounds(ratio),
                        "ratio_retained": bounds(intersection),
                        "expansion_below_original_ratio": max(0., .029-ratio.lo),
                        "expansion_above_original_ratio": max(0., ratio.hi-.0308),
                        "full_equal_sign_meV": enclose(ratio, atmosphere, 1),
                        "full_opposite_sign_meV": enclose(ratio, atmosphere, -1),
                        "retained_equal_sign_meV": enclose(intersection, atmosphere, 1),
                        "retained_opposite_sign_meV": enclose(intersection, atmosphere, -1),
                        "coupled_full_equal_sign_meV": enclose(ratio, atmosphere, 1, solar=solar),
                        "coupled_full_opposite_sign_meV": enclose(ratio, atmosphere, -1, solar=solar),
                        "coupled_retained_equal_sign_meV": enclose(intersection, atmosphere, 1, solar=solar),
                        "coupled_retained_opposite_sign_meV": enclose(intersection, atmosphere, -1, solar=solar),
                        "scaled_physical_witnesses_in_rectangle": inside})
print(json.dumps({"rectangles": results, "physical_takagi_controls": cases}, indent=2))
