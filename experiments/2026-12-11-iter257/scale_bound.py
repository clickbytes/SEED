"""Use exact mass homogeneity and independent scaled Takagi controls."""
import contextlib
import io
import json
import math
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(ROOT / "2026-12-11-iter252/enclose.py"))
I, dec = prior["I"], prior["dec"]
audit = prior["audit"]
s0 = dec(".002514")


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name)
                      .read_text(encoding="utf-8-sig"))


def interval_result(branch, bounds):
    mass = I(*bounds)
    window = I(dec("2.999").lo, dec("3.001").hi)
    center_required = s0*(dec("3.000")/mass).square()
    window_required = s0*(window/mass).square()
    return {"branch": branch, "baseline_meV": bounds,
            "scale_for_exact_target_eV2": [center_required.lo, center_required.hi],
            "scale_for_mass_window_eV2": [window_required.lo, window_required.hi],
            "baseline_scale_disjoint": window_required.hi < s0.lo or s0.hi < window_required.lo}


def scaled_takagi(point, alignment, op, scale):
    row = np.array(point)
    _, _, charged, _ = audit["SHARED"]["blocks"](row[None, :], op, np.zeros(1))
    ue = np.eye(3, dtype=complex)
    ue[:2, :2] = audit["sorted_left"](charged[0])[:, ::-1]
    rnu, alpha = row[5:]
    h = 6*(1+rnu)/np.sqrt(rnu)-8*np.cos(alpha)
    epsilon = 8/(h+np.sqrt(h*h-400))
    a = np.array([0, 1, -1])
    b = np.array([1, 2, 0]) if alignment else np.array([1, 0, 2])
    M = np.outer(a, a)+epsilon*np.exp(1j*alpha)*np.outer(b, b)
    _, spectrum, _ = audit["takagi_by_hermitian_eigensystem"](M)
    U, _, diag = audit["takagi_by_hermitian_eigensystem"](M*np.sqrt(scale)/spectrum[-1])
    pmns = ue.conj().T@U
    diag = np.abs(np.diag(diag))
    return float(abs(pmns[0, 1]**2*diag[1]+pmns[0, 2]**2*diag[2])*1000.)


def audit_control(label, point, alignment, signs, op):
    left = audit["INV"]["up_rotation"](signs)
    baseline = audit["observe"](np.array([point]), left, alignment, op)
    mass = baseline["mee_meV"]
    gate = audit["forward_gate_and_determinant"](np.array(point), left, alignment, op, signs)["independent_gate"]
    target_scale = .002514*(3/mass)**2
    scales = [.002507, .002514, .002520, target_scale]
    controls = []
    for scale in scales:
        direct = scaled_takagi(point, alignment, op, scale)
        expected = mass*math.sqrt(scale/.002514)
        assert abs(direct-expected) < 1e-10
        controls.append({"scale_eV2": scale, "direct_scaled_mass_meV": direct,
                         "mass_window_hit": 2.999 <= direct <= 3.001})
    return {"label": label, "gate": gate, "original_normalization_mass_meV": mass,
            "scale_shift_for_central_target_eV2": target_scale-.002514, "takagi_controls": controls}


data = read(252, "output-enclosure.txt")
best = data["enclosures"][-1]
bands = [interval_result(label, best[f"{label}_sign_meV"]) for label in ("equal", "opposite")]
controls = read(242, "output-mismatch.txt")
midpoint = read(221, "output-midpoint.txt")
by_name = next(r for r in read(219, "results.json")["alignments"] if r["alignment"] == "102")
witness = next(r for r in midpoint["witnesses"] if r["alignment"] == "102")
cases = [audit_control("221-102-central-control", witness["physical"], 0, by_name["signs"], by_name["operator"])]
cases.extend(audit_control("242-120-"+row["anchor"], row["physical"], 1, row["signs"], [3, 4.5, 1/6])
             for row in controls["trials"] if not row["direction"] and row["verified_angles_and_gate"])
print(json.dumps({"scale_enclosures": bands, "saved_point_rescalings": cases}, indent=2))
