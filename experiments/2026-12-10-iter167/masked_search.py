"""Probe 206. Paired, in-family synthetic retrieval with a sector feasibility mask."""

import json
import sys
from pathlib import Path

import numpy as np

PREVIOUS = Path(__file__).resolve().parents[1] / "2026-12-10-iter166"
sys.path.insert(0, str(PREVIOUS))
from flavour_rl import adjacent_ratios, catalogue, discrepancies


def sector_catalogue(assignments):
    """Generate mass ratios from single-sector SVDs without evaluating any mixing."""
    fourier = np.exp(2j*np.pi*np.outer(np.arange(3), np.arange(3))/3) / np.sqrt(3)
    ratios = []
    count = 0
    for columns, coefficients in [([0,1,2,3,6], fourier), ([0,1,4,5,7], fourier.conj())]:
        keys, inverse = np.unique(assignments[:, columns], axis=0, return_inverse=True)
        a, b, i, j, epsilon = keys.T
        left = np.column_stack((a+b, b, np.zeros(len(keys))))
        right = np.column_stack((i+j, j, np.zeros(len(keys))))
        matrix = epsilon[:, None, None]**(left[:, :, None]+right[:, None, :]) * coefficients
        singular = np.linalg.svd(matrix, compute_uv=False)
        ratios.append(np.log(adjacent_ratios(singular[:, ::-1]))[inverse.reshape(-1)])
        count += len(keys)
    return np.column_stack(ratios), count


def random_search(indices, evaluate, seed, budget, learning, threshold=3):
    """Only evaluated candidates contribute a reward. Stop on the first hit."""
    rng = np.random.default_rng(seed)
    logits = np.zeros(len(indices))
    calls = 0
    while calls < budget:
        weights = np.exp(logits-logits.max())
        policy = weights / weights.sum()
        mixed = .95*policy + .05/len(indices)
        actions = rng.choice(len(indices), min(32,budget-calls), p=mixed)
        rewards = []
        for action in actions:
            score = evaluate(indices[action])
            calls += 1
            if score <= threshold:
                return calls, True
            rewards.append(-np.log1p(score))
        if learning:
            advantage = (rewards-np.mean(rewards)) / max(np.std(rewards), 1e-12)
            weight = advantage * .95*policy[actions] / mixed[actions]
            gradient = np.bincount(actions, weights=weight, minlength=len(indices)) - policy*weight.sum()
            logits += .25*gradient/len(actions)
    return calls, False


def evaluate_target(training, by_sector, target, widths, seed):
    bound = discrepancies(by_sector, target[:4], widths[:4])
    feasible = np.flatnonzero(bound <= 3)
    reference = discrepancies(training, target, widths)
    assert len(feasible) and np.all(np.isin(np.flatnonzero(reference <= 3), feasible))
    assert np.all(bound <= reference + 1e-6)

    def evaluate(index):
        return np.max(np.abs(training[index]-target)/widths)

    budget = 3596
    result = dict(survivors=len(feasible))
    for method, learning in [("policy", True), ("uniform", False)]:
        calls, hit = random_search(feasible, evaluate, seed, budget, learning)
        result[method] = dict(calls=500+calls, hit=hit)
    order = feasible[np.lexsort((feasible, bound[feasible]))][:budget]
    for calls, index in enumerate(order, 1):
        if evaluate(index) <= 3:
            result["ordered"] = dict(calls=500+calls, hit=True)
            break
    else:
        result["ordered"] = dict(calls=500+len(order), hit=False)
    return result


def main():
    frozen = json.loads((PREVIOUS / "output-rl.txt").read_text(encoding="utf-8"))
    widths = np.array(frozen["log_widths"])
    assignments, training, _ = catalogue()
    masses, cost = sector_catalogue(assignments)
    assert cost == 500
    np.testing.assert_allclose(masses, training[:, :4], atol=1e-8, rtol=0)
    pool = np.setdiff1d(np.arange(len(training)), [p["planted"] for p in frozen["planted"]])
    planted = np.random.default_rng(16701).choice(pool, 32, replace=False)
    jitter = np.random.default_rng(16702).uniform(-.5, .5, (32,6))*widths
    record = {}
    for group in ("clean", "perturbed"):
        cases = []
        for n, index in enumerate(planted):
            target = training[index].copy()
            if group == "perturbed":
                target += jitter[n]
            case = evaluate_target(training, masses, target, widths, 16710+n)
            cases.append(dict(index=int(index), **case))
        summary = {method: dict(hits=sum(c[method]["hit"] for c in cases),
                                median_calls=float(np.median([c[method]["calls"] for c in cases])))
                   for method in ("policy","uniform","ordered")}
        record[group] = dict(summary=summary, cases=cases)
    return record


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, allow_nan=False))
