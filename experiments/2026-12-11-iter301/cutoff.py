"""Verify event-aware F1/F2 endpoint roots at three fixed log fractions."""
from contextlib import redirect_stdout
import io
import json
import math
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
scalar = event["scalar"]
saved = json.loads((ROOT / "2026-12-11-iter294" / "output-tangency.txt").read_text())["groups"]
lo, hi = [r["endpoint_GeV"] for r in saved]
fractions = (0., .20, .50, .80, 1.)
blocks = []
for index, steps in enumerate((400,800)):
    namespace["inputs"] = event["fixed_steps"](steps)
    roots = [np.array(row["grids"][index]["endpoint_root"]) for row in saved]
    nodes = []
    for q in fractions:
        module.M_PL_GEV = lo*math.exp(q*math.log(hi/lo))
        interp = roots[0][:3]**(1-q)*roots[1][:3]**q
        if q in (0.,1.):
            root = roots[int(q)]
            method = "archived event-aware control"
        else:
            root = event["solve"](scalar,interp[:2])
            method = "new event-aware solve"
        assert max(abs(root[3:])) < 1e-8
        nodes.append({"log_fraction":q,"endpoint_GeV":module.M_PL_GEV,"root":root.tolist(),"method":method,
                      "ratio_to_reduced":(root[:3]/roots[0][:3]).tolist(),
                      "root_minus_two_endpoint_log_interpolation_pct":(100*(root[:3]/interp-1)).tolist()})
    slopes = [(np.log(np.array(b["root"][:3])/a["root"][:3])/math.log(b["endpoint_GeV"]/a["endpoint_GeV"])).tolist()
              for a,b in zip(nodes,nodes[1:])]
    blocks.append({"steps":steps,"roots":nodes,"adjacent_log_slopes":slopes})
change = [np.max(abs(np.array(b["root"][:3])/a["root"][:3]-1)).item()
          for a,b in zip(blocks[0]["roots"],blocks[1]["roots"])]
print(json.dumps({"scalar_GeV":scalar,"root_order":["kappa","y_N","M_N","lambda","beta_lambda"],
                  "grids":blocks,"max_component_relative_step_change_by_node":change},indent=2))
