"""Independently audit the exact-eta endpoints outside iter207 envelopes."""
import json
import runpy
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
ROOT = HERE.parent
AUDIT = runpy.run_path(str(ROOT / "2026-12-11-iter204" / "independent_audit.py"))
RESULTS211 = json.loads((ROOT / "2026-12-11-iter211" / "results.json").read_text())
def main():
    checks = []
    for alignment, extremum in (("102", "min"), ("120", "max")):
        comp = next(c for c in RESULTS211["components"] if c["alignment"] == alignment)
        case_rows = [case for case in comp["cases"] if case["cap_degrees"] == 0]
        witness = (min if extremum == "min" else max)(
            (case["mass_extrema"][extremum]["attained"] for case in case_rows),
            key=lambda row: row["m_bb_meV"])
        left = AUDIT["INV"]["up_rotation"](comp["signs"])
        independent = AUDIT["observe"](np.asarray(witness["physical_inputs"])[None, :],
                                         left, int(alignment == "120"), comp["operator"], 0.)
        independent.update(AUDIT["forward_gate_and_determinant"](
            np.asarray(witness["physical_inputs"]), left, int(alignment == "120"),
            comp["operator"], comp["signs"], 0.))
        np.testing.assert_allclose([independent["mee_meV"],
                                    independent["delta_from_j_and_moduli_deg"],
                                    independent["independent_gate"]],
                                   [witness["m_bb_meV"], witness["delta_deg"], witness["gate"]],
                                   rtol=0, atol=1e-8)
        assert independent["takagi_offdiag_max"] < 1e-12
        assert independent["unitarity_max"] < 1e-12
        checks.append({"alignment": alignment, "extremum": extremum,
                       "iter211_seed": witness["seed"], "branch": witness["half"],
                       "recorded_gate": witness["gate"], "recorded_m_bb_meV": witness["m_bb_meV"],
                       "independent": independent})
    destination = HERE / "independent-extrema-results.json"
    destination.write_text(json.dumps(checks, indent=2) + "\n")
    print(json.dumps({"output": str(destination), "checks": checks}, indent=2))


if __name__ == "__main__":
    main()
