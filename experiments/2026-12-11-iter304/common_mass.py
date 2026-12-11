"""Verify common heavy masses by fixed-threshold inversion of the endpoint equations."""
from contextlib import redirect_stdout
from dataclasses import replace
import io
from itertools import combinations
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
scalar = event["scalar"]
saved = json.loads((ROOT / "2026-12-11-iter301" / "output-cutoff.txt").read_text())
outer = json.loads((ROOT / "2026-12-11-iter285" / "output-light-mass.txt").read_text())["groups"]
base_inputs = event["old_inputs"]


def adapted(light=.05, heavy=None):
    def inputs(*args):
        return replace(base_inputs(*args), steps=800, m_nu=light*1e-9, M_N=heavy)
    return inputs


nodes = []
for row in saved["grids"][-1]["roots"]:
    q, endpoint = row["log_fraction"], row["endpoint_GeV"]
    module.M_PL_GEV = endpoint
    bounds = []
    for light in (.06,.04):
        if q in (0.,1.):
            root = next(r["root"] for r in outer[0 if q==0 else -1]["rows"] if r["light_mass_eV"]==light)
        else:
            namespace["inputs"] = adapted(light)
            root = event["solve"](scalar,row["root"][:2]).tolist()
        assert max(abs(x) for x in root[3:]) < 1e-8
        bounds.append(root)
    nodes.append({"log_fraction":q,"endpoint_GeV":endpoint,"seed":row["root"][:2],
                  "sampled_mass_interval_GeV":[r[2] for r in bounds],"edge_roots_lower_upper":bounds})


def inverse(node, target):
    module.M_PL_GEV = node["endpoint_GeV"]
    namespace["inputs"] = adapted(heavy=target)
    root = event["solve"](scalar,node["seed"])
    light = float(root[1]**2*246.22**2/(2*target)*1e9)
    restored = module.decode(adapted(light)(scalar,*root[:2]))
    residuals = [float(restored["state"][4]), float(restored["beta_lambda"])]
    verified = bool(.04 <= light <= .06 and max(abs(x) for x in residuals) < 1e-8
                    and abs(restored["M_N"]/target-1) < 1e-12)
    return {"light_eV":light,"root":root.tolist(),"natural_threshold_GeV":restored["M_N"],
            "natural_threshold_residuals":residuals,"verified":verified}


pairs = []
for first,second in combinations(nodes,2):
    a,b = first["sampled_mass_interval_GeV"],second["sampled_mass_interval_GeV"]
    lo,hi = max(a[0],b[0]),min(a[1],b[1])
    entry = {"log_fractions":[first["log_fraction"],second["log_fraction"]],
             "sampled_intersection_GeV":[lo,hi] if lo<=hi else None,
             "sampled_gap_GeV":max(0.,lo-hi)}
    if lo<=hi:
        target = (lo+hi)/2
        entry["target_GeV"] = target
        entry["inverse_roots"] = [inverse(node,target) for node in (first,second)]
        entry["verified"] = all(row["verified"] for row in entry["inverse_roots"])
    pairs.append(entry)
print(json.dumps({"scalar_GeV":scalar,"nodes":nodes,"pairs":pairs},indent=2))
