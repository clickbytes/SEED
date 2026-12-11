"""Screen and refine alternatives against the complete iter221 target."""
from itertools import product
import json
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PREVIOUS = runpy.run_path(str(ROOT / "2026-12-11-iter225" / "catalogue_120.py"))
Q = PREVIOUS["Q"]
INV = Q["INVERSE"]
AUDIT = PREVIOUS["AUDIT"]
KNOWN = (3.0, 4.5, 1/6)


def read(iteration, name):
    return json.loads((ROOT / f"2026-12-11-iter{iteration}" / name).read_text(encoding="utf-8-sig"))


MIDPOINT = read(221, "output-midpoint.txt")
TARGET = np.array([*MIDPOINT["target"], MIDPOINT["derived_solar"]])
TOL = np.array([*MIDPOINT["tolerance"], MIDPOINT["derived_solar_tolerance"]])


def evaluate(points, group):
    left = INV["up_rotation"](group["signs"])
    alignment = int(group["alignment"] == "120")
    _, gate, model, lepton, valid = Q["evaluate"](points, left, group, 1, 0)
    forward = INV["SHARED"]["evaluate"](model, alignment, left, group["operator"])
    obs = np.column_stack((lepton[:, 0], lepton[:, 1], forward[:, 11], forward[:, 12], forward[:, 10]))
    loss = np.max(np.abs((obs - TARGET) / TOL), axis=1)
    feasible = valid & (gate <= 1)
    rank = np.where(feasible, loss, 1e6 + np.minimum(gate, 1e5))
    return rank, gate, model, obs, feasible


def record(points, group, check=False):
    rank, gate, model, obs, feasible = evaluate(points, group)
    index = int(rank.argmin())
    witness = dict(group, gate=float(gate[index]), feasible=bool(feasible[index]),
                   maximum_scaled_residual=float(np.max(np.abs((obs[index] - TARGET) / TOL))),
                   observables=obs[index].tolist(), unit=points[index].tolist(), rank=float(rank[index]))
    if check and (feasible[index] or witness["gate"] < 1000):
        left = INV["up_rotation"](group["signs"])
        alignment = int(group["alignment"] == "120")
        audit = AUDIT["forward_gate_and_determinant"](model[index], left, alignment, group["operator"], group["signs"])
        lepton = AUDIT["observe"](model[index:index+1], left, alignment, group["operator"])
        solar, atmosphere, reactor = audit["mixing_angles"]
        reconstructed = [lepton["delta_from_j_and_moduli_deg"], lepton["mee_meV"], atmosphere, reactor, solar]
        np.testing.assert_allclose(reconstructed, obs[index], rtol=0, atol=1e-8)
        if feasible[index]:
            np.testing.assert_allclose(audit["independent_gate"], gate[index], rtol=0, atol=1e-8)
        witness["independent_gate"] = audit["independent_gate"]
    return witness, int(feasible.sum()), int((feasible & (rank <= 1)).sum())


def fit(group, anchor, seed):
    rng = np.random.default_rng(seed)
    population = rng.random((80, 7))
    population[0] = anchor
    population[1:12] = np.clip(anchor + rng.normal(0, .06, (11, 7)), 0, 1)
    rank = evaluate(population, group)[0]
    for _ in range(240):
        order = rng.permutation(80)
        positions = order.argsort()[:, None]
        offsets = rng.choice(np.arange(1, 80), 3, replace=False)
        a, b, c = population[order[(positions+offsets) % 80]].transpose(1, 0, 2)
        donor = np.clip(a+.70*(b-c), 0, 1)
        cross = rng.random(population.shape) < .85
        cross[np.arange(80), rng.integers(7, size=80)] = True
        trial = np.where(cross, donor, population)
        trial_rank = evaluate(trial, group)[0]
        improves = trial_rank <= rank
        population[improves], rank[improves] = trial[improves], trial_rank[improves]
    return record(population, group, check=True)[0] | {"seed": seed}


def main():
    base_group = {"alignment": "120", "mirror": 1, "root": 1}
    positive = next(r for r in MIDPOINT["witnesses"] if r["alignment"] == "102")
    control = record(np.array([positive["unit"]]), dict(base_group, alignment="102", signs=[-1, 1], operator=KNOWN),
                     check=True)[0]
    assert control["feasible"] and control["maximum_scaled_residual"] < 1
    comparator = max((r["attained_max"] for r in read(224, "results.json")["groups"]
                      if r["alignment"] == "120" and r["attained_max"]), key=lambda r: r["m_bb_meV"])
    group = dict(base_group, signs=comparator["signs"], operator=KNOWN)
    baseline = record(np.array([comparator["unit_coordinates"]]), group, check=True)[0]
    rng = np.random.default_rng(23301)
    points = rng.random((2048, 7))
    anchors = PREVIOUS["anchors_206"]()
    points[1024:] = np.clip(anchors[np.arange(1024) % len(anchors)] + rng.normal(0, .10, (1024, 7)), 0, 1)
    operators = [tuple(op) for op in PREVIOUS["OPS"]["representatives"]() if op[0] != op[1] and tuple(op) != KNOWN]
    assert len(operators) == 26
    rows = []
    for operator, signs in product(operators, product((1, -1), repeat=2)):
        group = dict(base_group, operator=operator, signs=signs)
        best, feasible, hits = record(points, group)
        if hits:
            best, _, _ = record(points, group, check=True)
        rows.append({"best": best, "feasible_draws": feasible, "target_hits": hits})
    selected = {}
    for row in sorted(rows, key=lambda row: row["best"]["rank"]):
        best = row["best"]
        selected.setdefault(best["operator"], best)
    refined = []
    for row in list(selected.values())[:6]:
        group = {k: row[k] for k in ("operator", "signs", "alignment", "mirror", "root")}
        refined.extend(fit(group, row["unit"], seed) for seed in (23302, 23303))
    out = {"screen_evaluations": len(rows)*len(points), "positive_control": control,
           "comparison_224": baseline, "screen": rows, "refined": refined}
    destination = HERE / "output-alternatives.json"
    destination.write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8")
    print(destination)


if __name__ == "__main__":
    main()
