"""Independent forward audit of feasible iter209 class witnesses.

Uses iter198 only to map saved unit coordinates onto physical parameters;
recomputes CKM/PMNS, Jarlskog, delta, mee, gates, and determinant independently.
"""
import json
import runpy
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
ROOT = HERE.parent
AUDIT204 = runpy.run_path(str(ROOT / "2026-12-11-iter204" / "independent_audit.py"))
CHECK = runpy.run_path(str(ROOT / "2026-12-11-iter206" / "condition_q.py"))
CATALOGUE = json.loads((ROOT / "2026-12-11-iter209" / "output-catalogue.txt").read_text())


def main():
    results = []
    for group_index, group in enumerate(CATALOGUE["refined"]):
        eligible = [fit for fit in group["fits"] if fit["rank"] <= 1 and fit["delta"] is not None]
        if not eligible:
            continue
        witness = min(eligible, key=lambda fit: fit["rank"])
        left = CHECK["INVERSE"]["up_rotation"](group["signs"])
        _branch_rank_no_holdout, gate, model, _, valid = CHECK["evaluate"](
            np.asarray(witness["unit"])[None, :], left, group, group["root"], 0,
            compute_holdout=False)
        if not bool(valid[0]):
            raise AssertionError(f"iter209 group {group_index} witness unexpectedly invalid")
        point = model[0]
        alignment = int(group["alignment"] == "120")
        independent = AUDIT204["observe"](model, left, alignment, group["operator"])
        independent.update(AUDIT204["forward_gate_and_determinant"](
            point, left, alignment, group["operator"], group["signs"]))
        # Iter209's ranking is gate-only on valid points. Its `root` field
        # selects an analytic inverse root, not a CP-half branch.
        reconstructed_rank = float(gate[0]) if bool(valid[0]) else float(_branch_rank_no_holdout[0])
        result = {
            "group": group_index, "operator": group["operator"],
            "alignment": group["alignment"], "signs": group["signs"],
            "mirror": group["mirror"], "root": group["root"],
            "seed": witness["seed"], "recorded_rank": witness["rank"],
            "recorded_gate": witness["gate"], "recorded_delta_deg": witness["delta"],
            "recorded_mee_meV": witness["mee_meV"],
            "reconstructed_rank": reconstructed_rank, "reconstructed_gate": float(gate[0]),
            **independent,
        }
        assert abs(result["reconstructed_gate"] - result["independent_gate"]) < 1e-9
        assert abs(result["recorded_rank"] - result["reconstructed_rank"]) < 1e-8
        assert abs(result["recorded_gate"] - result["independent_gate"]) < 1e-8
        assert abs(result["recorded_delta_deg"] - result["delta_from_j_and_moduli_deg"]) < 1e-7
        assert abs(result["recorded_mee_meV"] - result["mee_meV"]) < 1e-7
        assert abs(result["jq_quartet_12"] - result["jq_quartet_23"]) < 1e-14
        assert result["unitarity_max"] < 1e-12 and result["takagi_offdiag_max"] < 1e-12
        assert abs(result["det_total_argument_after_branch_sign_deg"]) < 1e-8
        results.append(result)

    (HERE / "audit-results.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
