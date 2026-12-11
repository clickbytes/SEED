import json
import runpy
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parents[1] / "experiments"


def test_conditioned_forward_score_without_lepton_holdout():
    check = runpy.run_path(str(ROOT / "2026-12-11-iter206" / "condition_q.py"))
    catalogue = json.loads((ROOT / "2026-12-11-iter209" / "output-catalogue.txt").read_text())
    group = next(row for row in catalogue["refined"]
                 if row["operator"] == [3, 4.5, 1 / 6] and row["alignment"] == "102")
    fit = min(group["fits"], key=lambda row: row["rank"])
    points = np.array([fit["unit"]])
    left = check["INVERSE"]["up_rotation"](group["signs"])
    rank, gate, reconstructed, holdout, allowed = check["evaluate"](
        points, left, group, group["root"], 0, compute_holdout=False
    )
    assert holdout is None and allowed[0]
    np.testing.assert_allclose(rank, gate, atol=1e-12, rtol=0)
    np.testing.assert_allclose(gate, [fit["gate"]], atol=1e-10, rtol=0)
    for half, penalty in ((0, 0), (1, 100)):
        rank, _, model, lepton, allowed = check["evaluate"](
            points, left, group, group["root"], half
        )
        assert allowed[0] and lepton[0, 0] < 180
        np.testing.assert_allclose(model, reconstructed, atol=1e-12, rtol=0)
        np.testing.assert_allclose(rank, gate + penalty, atol=1e-10, rtol=0)
