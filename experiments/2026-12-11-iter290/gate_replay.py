"""Reconstruct the physical gate components around the exact CP crossing."""
import json
from pathlib import Path
import runpy

import numpy as np

root = Path(__file__).resolve().parents[1]
A = runpy.run_path(str(root / "2026-12-11-iter204/independent_audit.py"))
INV = A["INV"]
S = INV["SHARED"]


def load(i, name):
    return json.loads((root / f"2026-12-11-iter{i}" / name).read_text(encoding="utf-8-sig"))


rows = []
for label, trial in [("exact-near-miss",load(288,"output-epigraph.txt")[0]),
                     ("finite-width",load(284,"output-smooth-gate.txt")["best"])]:
    physical = np.array([trial["physical"]])
    left = INV["up_rotation"](trial["signs"])
    op = trial["operator"]
    score = S["evaluate"](physical,1,left,op)[0]
    control = A["forward_gate_and_determinant"](physical[0],left,1,op,trial["signs"])
    recovered = A["observe"](physical,left,1,op)
    held = INV["CHECK"]["residual"](score[None,13:])[0]
    residuals = dict(zip(("Vus","down_ratio","Q","solar","atmospheric","reactor",
                          "quark_alpha","quark_gamma","R_CKM","heavy"), 
                         np.r_[abs(score[1:7]),held,physical[0,2]/2].tolist(), strict=True))
    low_rd = float(np.tan(.2169)**2)
    np.testing.assert_allclose(max(v for k,v in residuals.items() if k != "heavy"),
                               control["independent_gate"],atol=1e-10,rtol=0)
    rows.append({"case":label,"components":residuals,
                 "excursions":{k:v-1 for k,v in residuals.items() if v>1},
                 "rd_below_floor": low_rd-float(score[8]),
                 "quark_alpha_above_ceiling_deg": float(score[13])-91.5,
                 "Vus_above_high": float(score[7])-(S["CKM_CENTRE"][0]+3*S["CKM_WIDTH"][0]),
                 "mee_meV": recovered["mee_meV"],"delta_deg": recovered["delta_from_j_and_moduli_deg"]})
print(json.dumps(rows,indent=2))
