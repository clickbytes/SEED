"""Replay the lone 331 crossing meeting the two individual splitting screens."""
import json
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PREVIOUS = runpy.run_path(str(ROOT / "2026-12-11-iter335" / "equal_invariant_completion.py"))
read, solve = PREVIOUS["read"], PREVIOUS["SOLVE"]
OLD = PREVIOUS["LEGACY"]
TABLES = read(258,"nufit61_provenance.json")["normal_ordering_table"]


def passes(item):
    osc = dict(T12=item["solar_sin2"], T13=item["reactor_sin2"], T23=item["atmospheric_sin2"],
               DCP=item["phase"], DMA=item["scale_eV2"]*1000)
    return item["signs"] == [1,1] and .00007236 <= item["ratio"]*item["scale_eV2"] <= .00007823 and all(
        all(conf["intervals_3sigma"][key][0] <= val <= conf["intervals_3sigma"][key][1] for key,val in osc.items())
        for conf in TABLES.values())


def main():
    cases = read(331,"output-phase-bands.json")
    candidates = [x for row in cases for x in row["independent_scalar_window_crossings"] if passes(x)]
    assert len(candidates) == 1
    item = candidates[0]
    target = {"r": item["ratio"], "delta_deg": item["phase"], "solar_sin2": item["solar_sin2"],
              "reactor_sin2": item["reactor_sin2"], "atmospheric_sin2": item["atmospheric_sin2"],
              "atmospheric_eV2": item["scale_eV2"], "solar_eV2": item["ratio"]*item["scale_eV2"]}
    solve.__globals__.update(atm=target["atmospheric_sin2"], reactor=target["reactor_sin2"],
                             desired=PREVIOUS["same_positive_projector"])
    old_rows = read(335,"output-charged-equal.json")["selected_cases"]
    nearest = min(old_rows, key=lambda x: abs(x["target"]["reactor_sin2"]-target["reactor_sin2"]))
    trials = []
    for start, old in zip(OLD["starts120"]+OLD["starts102"],nearest["trials"],strict=True):
        labels = ("alignment","operator","signs","orientation")
        fit = solve(target,start,old["unit"] if all(old[k] == start[k] for k in labels) else None)
        p = np.array(fit["physical"])
        left = OLD["INV"]["up_rotation"](fit["signs"])
        fwd = OLD["audit"]["forward_gate_and_determinant"](p,left,int(fit["alignment"] == 120),
                                                            fit["operator"],fit["signs"])
        fit["gate_decomposition"] = {"shared": fwd["shared_gate"], "held_out_quark": fwd["held_out_quark_residuals"],
                                    "half_heavy_mixing": fit["heavy"]/2}
        if fit["verified"]:
            check = PREVIOUS["CHECK"]["compute"](fit,target["delta_deg"],target["atmospheric_eV2"])
            assert abs(check["aligned_signed_invariant"]-item["signed_invariants"][fit["alignment"]==120]) < 1e-9
            fit["independent_signed_CP"] = check
        trials.append(fit)
    best = {str(a): min((f for f in trials if f["alignment"] == a),key=lambda f:(not f["verified"],f["loss"]))
            for a in (102,120)}
    path = HERE / "output-complete-marginal.json"
    path.write_text(json.dumps({"target":target,"solar_inside_both":True,
                                "reference_signed_invariants":item["signed_invariants"],
                                "best":best,"pair":all(x["verified"] for x in best.values()),"trials":trials},
                               indent=2)+"\n", encoding="utf-8")
    print(path)


if __name__ == "__main__":
    main()
