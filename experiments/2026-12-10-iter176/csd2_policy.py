"""Compare a CSD2 policy gradient with uniform sampling and an exhaustive oracle."""

import json

import numpy as np


PHASE = np.arange(24) * (2*np.pi/24)
AXES = (np.arange(2), np.linspace(0.06, 0.20, 15), PHASE,
        np.linspace(0.04, 0.26, 12), PHASE)
SHAPE = tuple(map(len, AXES))
TARGET = np.array([0.3088, 0.470, 0.02248, 0.0299])
WIDTH = np.array([0.0067, 0.016, 0.00057, 0.00045])


def oracle():
    a = np.array([0, 1, -1])
    results = np.empty((*SHAPE, 4))
    for alignment, b in enumerate((np.array([1, 0, 2]), np.array([1, 2, 0]))):
        coeff = AXES[1][:, None] * np.exp(1j*PHASE)
        m = np.outer(a, a) + coeff[..., None, None] * np.outer(b, b)
        _, mass, vh = np.linalg.svd(m)
        nu = vh.conj().swapaxes(-1, -2)[..., ::-1]
        ratio = (mass[..., 1]**2-mass[..., 2]**2)/(mass[..., 0]**2-mass[..., 2]**2)
        for i, angle in enumerate(AXES[3]):
            for j, phase in enumerate(PHASE):
                c, s = np.cos(angle), np.sin(angle)*np.exp(1j*phase)
                correction = np.array([[c, s, 0], [-s.conjugate(), c, 0], [0, 0, 1]])
                pmns = correction @ nu
                assert np.max(abs(pmns.conj().swapaxes(-1, -2) @ pmns - np.eye(3))) < 1e-10
                assert np.max(abs(abs(pmns[..., 2, 0])**2 - 1/6)) < 1e-10
                power = abs(pmns)**2
                reactor = power[..., 0, 2]
                results[alignment, :, :, i, j] = np.stack(
                    (power[..., 0, 1]/(1-reactor), power[..., 1, 2]/(1-reactor),
                     reactor, ratio), axis=-1)
    return results


def search(loss, eligible, seed, learn):
    rng = np.random.default_rng(seed)
    logits = [np.zeros(n) for n in loss.shape]
    best = float("inf")
    hit = False
    for _ in range(48):
        samples, states = [], []
        for row in logits:
            p = np.exp(row - max(row))
            p /= sum(p)
            q = 0.9*p + 0.1/len(p)
            actions = rng.choice(len(p), 32, p=q)
            samples.append(actions)
            states.append((row, p, q, actions))
        idx = tuple(samples)
        batch = loss[idx]
        best = min(best, float(batch.min()))
        hit |= bool(eligible[idx].any())
        if learn:
            reward = -batch
            advantage = reward - reward.mean()
            for row, p, q, actions in states:
                w = advantage * 0.9*p[actions]/q[actions]
                grad = (np.bincount(actions, weights=w, minlength=len(p)) - p*w.sum())/len(w)
                row += 0.60 * grad
    return {"seed": seed, "best_loss": best, "eligible": hit}


if __name__ == "__main__":
    observables = oracle()
    residual = (observables-TARGET)/WIDTH
    loss = np.log1p(np.mean(residual**2, axis=-1))
    eligible = np.max(abs(residual), axis=-1) <= 2
    runs = {label: [search(loss, eligible, seed, learn)
                    for seed in range(17601, 17613)]
            for label, learn in (("rl", True), ("uniform", False))}
    minima = np.unravel_index(loss.argmin(), SHAPE)
    print(json.dumps({
        "support": loss.size, "eligible_count": int(eligible.sum()),
        "eligible_by_alignment": eligible.reshape(2,-1).sum(axis=1).tolist(),
        "optimum_loss": float(loss[minima]),
        "optimum_actions": [int(i) for i in minima],
        "optimum_observables": observables[minima].tolist(),
        "samplers": {label: {
            "median_best_loss": float(np.median([r["best_loss"] for r in results])),
            "eligible_runs": sum(r["eligible"] for r in results),
            "runs": results,
        } for label, results in runs.items()},
    }, indent=2))
