"""Reconstruct the archived fixed-phase witnesses from physical coordinates."""
import json
import math
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name).read_text(encoding="utf-8-sig"))


AUDIT = runpy.run_path(str(ROOT / "2026-12-11-iter204" / "independent_audit.py"))
if "audit_rows" not in globals():
    prior = read(305, "output-reactor.txt")
    row = next(row for row in prior if abs(row["reactor_sin2"]-.02157) < 1e-12)
    audit_rows = [(row["reactor_sin2"], case) for case in row["crossings"]]
table = read(258, "nufit61_provenance.json")["normal_ordering_table"]
archive = []
for reactor_sin2, case in audit_rows:
    assert case["pair"]
    target = case["target"]
    scale = target["atmospheric_eV2"]
    assert abs(target["solar_eV2"]-target["r"]*scale) < 1e-16
    expected = [target["solar_sin2"], case["atmospheric_sin2"], reactor_sin2]
    samples = []
    for saved in case["trials"]:
        if not saved["verified"]:
            continue
        p = np.asarray(saved["physical"])
        align = int(saved["alignment"] == 120)
        signs, op = saved["signs"], saved["operator"]
        left = AUDIT["INV"]["up_rotation"](signs)
        gate = AUDIT["forward_gate_and_determinant"](p, left, align, op, signs)
        lepton = AUDIT["observe"](p[None, :], left, align, op)
        vector_a = np.array([0, 1, -1])
        vector_b = np.array([1, 2, 0] if align else [1, 0, 2])
        matrix = (np.outer(vector_a, vector_a)
                  +lepton["epsilon"]*np.exp(1j*p[6])*np.outer(vector_b, vector_b))
        _, eigen_masses, _ = AUDIT["takagi_by_hermitian_eigensystem"](matrix)
        assert eigen_masses[0]/eigen_masses[2] < 1e-7
        physical_masses = eigen_masses*np.sqrt(scale)/eigen_masses[2]
        solar_splitting = physical_masses[1]**2-physical_masses[0]**2
        atmospheric_splitting = physical_masses[2]**2-physical_masses[0]**2
        assert abs(solar_splitting-target["solar_eV2"]) < 1e-13
        assert abs(atmospheric_splitting-scale) < 1e-13
        s12, s23, s13 = gate["mixing_angles"]
        phase = lepton["delta_from_j_and_moduli_deg"]
        mass = lepton["mee_meV"]*math.sqrt(scale/.002514)
        assert lepton["jpmns_orientation"] == saved["orientation"]
        assert abs(phase-target["delta_deg"]) < 1e-7 and abs(mass-3) < 1e-8
        np.testing.assert_allclose([s12, s23, s13], expected, atol=1e-8, rtol=0)
        assert abs(p[5]-target["r"]) < 1e-12
        assert .13 <= p[1] <= .42 and p[2] <= 2 and gate["independent_gate"] <= 1
        assert abs(gate["independent_gate"]-saved["gate"]) < 1e-9
        coords = dict(T12=s12, T13=s13, T23=s23, DCP=phase, DMA=1000*scale)
        marginal = {}
        for label, release in table.items():
            tests = {k: release["intervals_3sigma"][k][0] <= v <= release["intervals_3sigma"][k][1]
                     for k, v in coords.items()}
            assert all(tests.values())
            center = release["DMA_best_fit"]
            err = release["DMA_errors_1sigma_minus_plus"]
            marginal[label] = {"all_scalar_3sigma": tests,
                               "DMA_scalar_one_error": center-err[0] <= coords["DMA"] <= center+err[1]}
        samples.append({"alignment": saved["alignment"], "signs": signs, "operator": op,
                        "orientation": saved["orientation"], "gate": gate["independent_gate"],
                        "mass_meV": mass, "physical_z": float(p[1]), "heavy_mixing": float(p[2]),
                        "solar_eV2": float(solar_splitting), "atmospheric_eV2": float(atmospheric_splitting),
                        "coords": coords, "retrospective_checks": marginal})
    assert {s["alignment"] for s in samples} == {102, 120}
    archive.append({"target": target, "samples": samples})
if __name__ == "__main__":
    path = HERE / "output-independent.json"
    path.write_text(json.dumps(archive, indent=2)+"\n", encoding="utf-8")
    print(path)
