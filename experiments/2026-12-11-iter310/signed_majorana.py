"""Reproduce the signed invariant and its identity with the e-mu modulus."""
import json
import math
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
AUDIT = runpy.run_path(str(ROOT / "2026-12-11-iter204" / "independent_audit.py"))


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name).read_text(encoding="utf-8-sig"))


def compute(trial, delta, scale, include_moduli=False, include_matrix=False):
    op, signs, orientation = (trial[k] for k in ("operator", "signs", "orientation"))
    idx = int(trial["alignment"] == 120)
    points = np.array([trial["physical"]])
    r, alpha = points[0, 5:]
    left = AUDIT["INV"]["up_rotation"](signs)
    lepton = AUDIT["observe"](points, left, idx, op)
    assert lepton["jpmns_orientation"] == orientation
    assert abs(lepton["delta_from_j_and_moduli_deg"]-delta) < 1e-7
    ga = AUDIT["forward_gate_and_determinant"](points[0], left, idx, op, signs)
    assert ga["independent_gate"] <= 1
    a = np.array([0, 1, -1])
    b = np.array([1, 2, 0] if idx else [1, 0, 2])
    model = np.outer(a, a)+lepton["epsilon"]*np.exp(1j*alpha)*np.outer(b, b)
    u, _, _ = AUDIT["takagi_by_hermitian_eigensystem"](model)
    _, _, charged, _ = AUDIT["SHARED"]["blocks"](points, op)
    u[:2] = np.linalg.svd(charged[0])[0][:, ::-1].conj().T @ u[:2]
    raw = (u[0, 1]*u[0, 2].conjugate())**2
    if orientation < 0:
        u = u.conj()
    canonical = (u[0, 1]*u[0, 2].conjugate())**2
    column_signs = np.array([-1, 1, -1])
    rephased = np.exp(1j*np.array([.37, 1.24, -2.13]))[:, None] * u * column_signs[None, :]
    assert abs((rephased[0,1]*rephased[0,2].conjugate())**2-canonical) < 1e-15
    m3 = 1000*math.sqrt(scale)
    m2 = m3*math.sqrt(r)
    mass = (u*np.array([0., m2, m3])[None, :]) @ u.T
    mee, emu = abs(mass[0, 0]), abs(mass[0, 1])
    assert abs(mee-3) < 1e-8
    electron = u[0, 1]*u[0, 2].conjugate()
    ratio = (u[1, 1]*u[1, 2].conjugate())/electron
    assert abs(ratio.imag) > 1e-5
    cross = (emu*emu-m2*m2*abs(u[0,1]*u[1,1])**2-m3*m3*abs(u[0,2]*u[1,2])**2)/(2*m2*m3)
    real_from_mee = (mee*mee-m2*m2*abs(u[0,1])**4-m3*m3*abs(u[0,2])**4)/(2*m2*m3)
    imag_from_moduli = (real_from_mee*ratio.real-cross)/ratio.imag
    assert abs(imag_from_moduli-canonical.imag) < 1e-12
    result = {"alignment": trial["alignment"], "signs": signs, "quark_orientation": orientation,
            "raw_signed_invariant": float(raw.imag), "aligned_signed_invariant": float(canonical.imag),
            "common_real_component": float(canonical.real), "emu_meV": float(emu),
            "aligned_phase_degrees": float(np.degrees(np.angle(canonical))),
            "reconstructed_signed_invariant": float(imag_from_moduli),
            "redundancy_absolute_error": float(abs(imag_from_moduli-canonical.imag))}
    if include_moduli:
        result["moduli_meV"] = {name: float(abs(mass[i,j])) for name,(i,j) in
            zip(("ee","emu","etau","mumu","mutau","tautau"), ((0,0),(0,1),(0,2),(1,1),(1,2),(2,2)))}
        ratios = u[:,1]*u[:,2].conjugate()/electron
        result["row_ratios"] = [[float(z.real),float(z.imag)] for z in ratios]
    if include_matrix:
        result["oriented_pmns"] = u
    return result


def main():
    cases = []
    for row in read(289, "output-charged-curve.txt")["rows"]:
        if row["pair"]:
            cases.append((289, row, .02270457184752106))
    for iteration, filename in [(305, "output-reactor.txt"), (309, "output-corridor.txt")]:
        for parent in read(iteration, filename):
            for row in parent["crossings"]:
                if row["pair"]:
                    cases.append((iteration, row["target"] | {"trials": row["trials"]}, parent["reactor_sin2"]))
    result = []
    for iteration, case, reactor in cases:
        checks = [compute(trial, case["delta_deg"], case["atmospheric_eV2"])
                  for trial in case["trials"] if trial["verified"]]
        assert {rec["alignment"] for rec in checks} == {102, 120}
        result.append({"iteration": iteration, "r": case["r"], "reactor_sin2": reactor,
                       "delta_deg": case["delta_deg"], "samples": checks})
    path = HERE / "output-majorana-invariant.json"
    path.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
