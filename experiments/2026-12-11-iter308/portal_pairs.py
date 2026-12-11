"""Re-solve common-mass cutoff pairs at midpoint and lower-quartile targets."""
from contextlib import redirect_stdout
from dataclasses import replace
import io
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
with redirect_stdout(io.StringIO()):
    event = runpy.run_path(str(ROOT / "2026-12-11-iter274" / "event_check.py"))
module, namespace = event["module"], event["namespace"]
module.decode = event["event_decode"]
scalar = event["scalar"]
saved = json.loads((ROOT / "2026-12-11-iter304" / "output-overlap.txt").read_text())
nodes = {r["log_fraction"]:r for r in saved["nodes"]}


def adapted(steps, light=.05, heavy=None):
    def inputs(*args):
        return replace(event["old_inputs"](*args), steps=steps, m_nu=light*1e-9, M_N=heavy)
    return inputs


def inverse(steps, node, target, original):
    module.M_PL_GEV = node["endpoint_GeV"]
    namespace["inputs"] = adapted(steps, heavy=target)
    root = event["solve"](scalar,original["root"][:2])
    light = float(root[1]**2*246.22**2/(2*target)*1e9)
    natural = module.decode(adapted(steps,light)(scalar,*root[:2]))
    residuals = [float(natural["state"][4]), float(natural["beta_lambda"])]
    verified = bool(.04 <= light <= .06 and max(abs(r) for r in residuals) < 1e-8
                    and abs(natural["M_N"]/target-1) < 1e-12)
    return {"light_eV":light,"root":root.tolist(),"natural_threshold_GeV":natural["M_N"],
            "natural_threshold_residuals":residuals,"verified":verified}


rows = []
for pair in saved["pairs"]:
    if not pair.get("verified"):
        continue
    low,high = pair["sampled_intersection_GeV"]
    groups = []
    for location,target in [("midpoint",pair["target_GeV"]),("lower_quarter",low+(high-low)/4)]:
        controls = pair["inverse_roots"]
        details = []
        for steps in (400,800):
            if location == "midpoint" and steps == 800:
                fits = controls
            else:
                fits = [inverse(steps,nodes[frac],target,control)
                        for frac,control in zip(pair["log_fractions"],controls)]
            portal_lo,portal_hi = [fit["root"][0] for fit in fits]
            details.append({"steps":steps,"roots":fits,"portal_gap":portal_hi-portal_lo,
                            "portal_relative_percent":100*(portal_hi/portal_lo-1),
                            "independent_box_contact_width_percent":100*abs(portal_hi-portal_lo)/(portal_hi+portal_lo)})
        groups.append({"target_location":location,"mass_GeV":target,"details":details,
                       "abs_portal_gap_step_change":abs(details[1]["portal_gap"]-details[0]["portal_gap"])})
    rows.append({"cutoff_fractions":pair["log_fractions"],"groups":groups})
print(json.dumps({"scalar_GeV":scalar,"pairs":rows},indent=2))
