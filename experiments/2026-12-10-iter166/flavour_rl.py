"""Reproduce the registered two-suppression search (iteration 166). NumPy only."""

import argparse
import json
import sys
from itertools import product
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "research/electron-proton-seed/a4-composite-seed"))
from texture_uncertainty import ANGLE_ERRORS, CENTRAL_ANGLES, CENTRAL_MASSES, MASS_ERRORS

OPTIONS = (
    (1, 2), (1, 2), (1, 2, 3, 4), (0, 1, 2, 3), (0, 1, 2), (0, 1, 2),
    (0.16, 0.20, 0.24, 0.28, 0.32), (0.16, 0.20, 0.24, 0.28, 0.32), (0, np.pi / 2),
)
SIZES = tuple(map(len, OPTIONS))
LABELS = ("yu/yc", "yc/yt", "yd/ys", "ys/yb", "s12", "s23")
BATCH, UPDATES = 64, 64


def adjacent_ratios(masses):
    return masses[..., :-1] / masses[..., 1:]


def mixing_coordinates(ckm):
    """The two training sines, the reserved sine and the CP phase in radians."""
    s13 = abs(ckm[..., 0, 2])
    c13sq = 1 - s13**2
    c13 = np.sqrt(c13sq)
    s12 = abs(ckm[..., 0, 1]) / c13
    s23 = abs(ckm[..., 1, 2]) / c13
    c12 = np.sqrt(np.maximum(0, 1 - s12**2))
    c23 = np.sqrt(np.maximum(0, 1 - s23**2))
    j = (ckm[..., 0, 0] * ckm[..., 1, 1] *
         ckm[..., 0, 1].conj() * ckm[..., 1, 0].conj()).imag
    # Multiply sin(delta) and cos(delta) by the same non-negative denominator.
    cos_term = abs(ckm[..., 1, 0])**2 - (s12*c23)**2 - (c12*s23*s13)**2
    delta = np.arctan2(2 * j / c13sq, cos_term)
    return np.stack((s12, s23, s13, delta), axis=-1)


def observables(up, down):
    rotations = []
    ratios = []
    for matrix in (up, down):
        left, singular, _ = np.linalg.svd(matrix)
        rotations.append(left[..., :, ::-1])
        ratios.append(adjacent_ratios(singular[..., ::-1]))
    ckm = rotations[0].conj().swapaxes(-1, -2) @ rotations[1]
    return np.concatenate((*ratios, mixing_coordinates(ckm)), axis=-1)


def catalogue():
    assignments = np.asarray(list(product(*OPTIONS)))
    a, b, i, j, k, l, p, q, phase = assignments.T
    fourier = np.exp(2j*np.pi*np.outer(np.arange(3), np.arange(3))/3) / np.sqrt(3)

    def suppression(base, first_gap, second_gap):
        return np.column_stack((base**(first_gap+second_gap), base**second_gap, np.ones_like(base)))

    up = suppression(p, a, b)[:, :, None] * fourier * suppression(p, i, j)[:, None, :]
    down = suppression(q, a, b)[:, :, None] * fourier.conj() * suppression(q, k, l)[:, None, :]
    down[:, 1, :] *= np.exp(1j*phase[:, None])
    values = observables(up, down)
    # Zero mixing is an arbitrarily bad fit to a positive target, with finite returns.
    training = np.log(np.maximum(values[:, :6], np.finfo(float).tiny))
    return assignments, training, values[:, 6:]


def control():
    """Independently construct the PDG rotation and check all quadrants via SVD."""
    identity = np.diag([0.01, 0.2, 1.0])
    np.testing.assert_allclose(observables(identity, identity)[:7], [.05, .2, .05, .2, 0, 0, 0])
    s12, s23, s13 = .3, .2, .07
    c12, c23, c13 = np.sqrt(1 - np.square([s12, s23, s13]))
    r12 = np.array([[c12,s12,0],[-s12,c12,0],[0,0,1]])
    r23 = np.array([[1,0,0],[0,c23,s23],[0,-s23,c23]])
    for delta in (-2.2, -.8, .8, 2.2):
        z = s13*np.exp(-1j*delta)
        r13 = np.array([[c13,0,z],[0,1,0],[-z.conjugate(),0,c13]])
        coordinates = observables(identity, r23 @ r13 @ r12 @ identity)
        np.testing.assert_allclose(coordinates[4:], [s12, s23, s13, delta], atol=1e-12)


def train_policy(discrepancy, seed):
    """Episode state is the charge/grid prefix. Terminal reward is the only feedback."""
    rng = np.random.default_rng(seed)
    logits = [np.zeros((n_prev, n)) for n_prev, n in zip((1, *SIZES[:-1]), SIZES)]
    seen = np.zeros(len(discrepancy), dtype=bool)
    batch_medians = []
    for _ in range(UPDATES):
        previous = np.zeros(BATCH, dtype=int)
        decisions = []
        for table in logits:
            rows = table[previous]
            weights = np.exp(rows - rows.max(axis=1, keepdims=True))
            policy = weights / weights.sum(axis=1, keepdims=True)
            mixed = .95 * policy + .05 / table.shape[1]
            cdf = mixed.cumsum(axis=1)
            cdf[:, -1] = 1
            action = (rng.random((BATCH, 1)) >= cdf).sum(axis=1)
            decisions.append((previous, policy, mixed, action))
            previous = action
        indices = np.ravel_multi_index(tuple(d[3] for d in decisions), SIZES)
        seen[indices] = True
        scores = discrepancy[indices]
        batch_medians.append(float(np.median(scores)))
        reward = -np.log1p(scores)
        advantage = (reward - reward.mean()) / max(reward.std(), 1e-12)
        for table, (context, policy, mixed, action) in zip(logits, decisions):
            batch = np.arange(BATCH)
            # Exact score function for the mixture used to draw the action.
            weight = advantage * .95 * policy[batch, action] / mixed[batch, action]
            gradient = -policy.copy()
            gradient[batch, action] += 1
            np.add.at(table, context, .25 / BATCH * weight[:, None] * gradient)
    indices = np.flatnonzero(seen)
    winner = int(indices[np.argmin(discrepancy[indices])])
    return dict(index=winner, best=float(discrepancy[winner]), unique=len(indices),
                first_batch=batch_medians[0], last_batch=batch_medians[-1]), indices


def paired_search(discrepancy, seed):
    learned, indices = train_policy(discrepancy, seed)
    draws = np.random.default_rng(seed).integers(len(discrepancy), size=BATCH*UPDATES)
    unique = np.unique(draws)
    random_best = int(unique[np.argmin(discrepancy[unique])])
    uniform = dict(index=random_best, best=float(discrepancy[random_best]), unique=len(unique))
    return dict(seed=seed, rl=learned, uniform=uniform), indices


def discrepancies(training, target, widths):
    return np.max(np.abs(training - target) / widths, axis=1)


def run():
    control()
    assignments, training, reserved = catalogue()
    relative = MASS_ERRORS / CENTRAL_MASSES
    widths = np.r_[(relative[:, :-1] + relative[:, 1:]).ravel(), ANGLE_ERRORS[:2]/CENTRAL_ANGLES[:2]]
    plant_indices = np.random.default_rng(16691).choice(len(training), 16, replace=False)
    plants = []
    for n, index in enumerate(plant_indices):
        scores = discrepancies(training, training[index], widths)
        comparison, _ = paired_search(scores, 16700+n)
        plants.append(dict(planted=int(index), oracle=float(scores.min()), **comparison))
    instrument = all(x["oracle"] < 1e-8 for x in plants)
    retrieval = sum(x["rl"]["best"] <= 3 for x in plants)
    target = np.log(np.r_[adjacent_ratios(CENTRAL_MASSES).ravel(), CENTRAL_ANGLES[:2]])
    scores = discrepancies(training, target, widths)
    oracle = int(np.argmin(scores))
    runs = []
    seen = np.zeros(len(scores), dtype=bool)
    for seed in range(16600, 16608):
        result, indices = paired_search(scores, seed)
        runs.append(result)
        seen[indices] = True
    chosen = min((r["rl"]["index"] for r in runs), key=lambda k: (scores[k], k))
    rng = np.random.default_rng(16692)
    null_best = []
    for _ in range(2047):
        offsets = rng.uniform(-np.log(2), np.log(2), (2, 3))
        jitter = np.r_[(offsets[:, :-1]-offsets[:, 1:]).ravel(), rng.uniform(-np.log(2), np.log(2), 2)]
        null_best.append(float(discrepancies(training, target+jitter, widths).min()))
    tail = int(np.count_nonzero(np.array(null_best) <= scores[oracle]))
    p_value = (1+tail)/(1+len(null_best))
    gates = dict(G0=instrument and retrieval >= 8, G1=bool(scores[chosen] <= 3), G2=p_value <= .001)
    result = dict(assignments=len(assignments), observables=LABELS, log_widths=widths.tolist(),
                  planted=plants, rl_plant_hits=retrieval, controls_passed=instrument,
                  runs=runs, rl_unique_all_runs=int(seen.sum()), oracle_index=oracle,
                  oracle_assignment=assignments[oracle].tolist(), oracle_best=float(scores[oracle]),
                  oracle_coordinate_residuals=((training[oracle]-target)/widths).tolist(),
                  rl_winner=chosen, null_size=len(null_best), null_at_least_as_good=tail,
                  null_median=float(np.median(null_best)), conditional_p=p_value, gates=gates)
    if all(gates.values()):
        gap = reserved[chosen] - CENTRAL_ANGLES[[3, 2]]
        gap[1] = (gap[1]+np.pi) % (2*np.pi)-np.pi
        result["reserved"] = dict(predicted=reserved[chosen].tolist(),
                                  passes=bool(np.all(abs(gap) <= 3*ANGLE_ERRORS[[3, 2]])))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="save JSON after all gates have been evaluated")
    args = parser.parse_args()
    record = json.dumps(run(), indent=2, allow_nan=False)
    if args.output:
        temporary = args.output.with_suffix(".tmp")
        temporary.write_text(record+"\n", encoding="utf-8")
        temporary.replace(args.output)
    else:
        print(record)
