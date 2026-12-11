"""Replay the Q screening and continue new 120 witnesses to the N target."""
from itertools import product
import json
from pathlib import Path
import runpy

import numpy as np


ROOT = Path(__file__).resolve().parents[1]


def directory(iteration):
    return ROOT / f"2026-12-11-iter{iteration}"


def read(iteration, name):
    return json.loads((directory(iteration) / name).read_text(encoding="utf-8-sig"))


def key(group):
    return tuple(group["operator"]), tuple(group["signs"]), group["alignment"], group["mirror"], group["root"]


def main():
    q = runpy.run_path(str(directory(209) / "widen_catalogue.py"))
    n = runpy.run_path(str(directory(221) / "e17_midpoint.py"))
    audit = n["TOOLS"]["AUDIT"]
    target = read(221, "output-midpoint.txt")
    saved = read(209, "output-catalogue.txt")
    prior = list(saved["grid_hits"]) + [r for r in saved["refined"] if any(f["rank"] <= 1 for f in r["fits"])]
    prior += [r for r in read(216, "output-refinement.txt")["fits"] if r["fit"]["rank"] <= 1]
    seen = {key(r) for r in prior}
    exceptions = {tuple(r["operator"]) for r in read(220, "output-vertex.json")["z_ceilings"]}
    units = np.random.default_rng(22003).random((2048, 7))
    strata, hits = 0, []
    for signs in product((1, -1), repeat=2):
        left = q["CHECK"]["INVERSE"]["up_rotation"](signs)
        for op in q["OPS"]["representatives"]():
            if op[0] == op[1]:
                continue
            branch = int(tuple(op) in exceptions or op[0] > op[1])
            for alignment in ("102", "120"):
                group = {"operator": op, "signs": signs, "root": branch, "mirror": 1, "alignment": alignment}
                strata += 1
                ranks, gates, models = q["evaluate"](units, left, group)
                for idx in np.flatnonzero(ranks <= 1):
                    model = models[idx]
                    checked = audit["forward_gate_and_determinant"](model, left, int(alignment == "120"), op, signs)
                    phase = audit["observe"](model[None, :], left, int(alignment == "120"), op)
                    np.testing.assert_allclose(checked["independent_gate"], gates[idx], atol=1e-9, rtol=0)
                    record = dict(group, draw=int(idx), known=key(group) in seen,
                                  unit=units[idx].tolist(), gate=float(gates[idx]), physical=model.tolist(),
                                  delta=phase["delta_from_j_and_moduli_deg"], mee_meV=phase["mee_meV"],
                                  q_forward=checked["charged_ratio"])
                    if not record["known"] and alignment == "120":
                        entry = dict(group, best={"unit_coordinates": units[idx].tolist()})
                        record["midpoint"] = n["solve"](entry, np.array(target["target"]), target["derived_solar"])
                    hits.append(record)
    assert strata == 216
    print(json.dumps({"discrete_strata": strata, "evaluations": strata * len(units),
                      "previous_passing_keys": len(seen), "hits": hits}, indent=2))


if __name__ == "__main__":
    main()
