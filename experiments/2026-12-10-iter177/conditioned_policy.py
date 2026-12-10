"""Reproduce the exact CSD2 amplitude profiling and conditioned policies."""

import json
import runpy
from pathlib import Path

import numpy as np


PRIOR = runpy.run_path(str(Path(__file__).parent.parent / "2026-12-10-iter176" / "csd2_policy.py"))
PHASE = np.arange(96)*2*np.pi/96
ANGLES = np.linspace(0.04, 0.26, 45)


def section(ratio):
    a = np.array([0, 1, -1])
    term = 6*(1+ratio)/np.sqrt(ratio) - 8*np.cos(PHASE)
    root_gap = np.sqrt(term**2 - 400)
    low, high = 8/(term+root_gap), (term+root_gap)/50
    valid = (low >= 0.06) & (low <= 0.20)
    if np.any((high >= 0.06) & (high <= 0.20)):
        raise RuntimeError("The upper root enters the support; include it in the policy.")
    loss = np.full((2, len(PHASE), len(ANGLES), len(PHASE)), 100.0)
    eligible = np.zeros_like(loss, dtype=bool)
    parameters = np.zeros((*loss.shape, 3))
    c = np.cos(ANGLES)[None, :, None, None]
    s = np.sin(ANGLES)[None, :, None, None]*np.exp(1j*PHASE)[None, None, :, None]
    max_error = 0.0
    for alignment, b in enumerate((np.array([1, 0, 2]), np.array([1, 2, 0]))):
        coeff = low[valid] * np.exp(1j*PHASE[valid])
        m = np.outer(a, a) + coeff[:, None, None]*np.outer(b, b)
        _, mass, vh = np.linalg.svd(m)
        max_error = max(max_error, float(np.max(abs((mass[:,1]/mass[:,0])**2-ratio))))
        nu = vh.conj().swapaxes(-1, -2)[..., ::-1]
        # Build the first two rows of the charged-lepton rotated PMNS matrix.
        e = nu[:, 0, None, None, :]
        mu = nu[:, 1, None, None, :]
        ep = abs(c*e+s*mu)**2
        mup = abs(-s.conj()*e+c*mu)**2
        th13 = ep[...,2]
        values = np.stack((ep[...,1]/(1-th13), mup[...,2]/(1-th13), th13), axis=-1)
        res = (values-PRIOR["TARGET"][:3])/PRIOR["WIDTH"][:3]
        mass_res = (ratio-PRIOR["TARGET"][3])/PRIOR["WIDTH"][3]
        loss[alignment,valid] = np.log1p((np.sum(res**2, axis=-1)+mass_res**2)/4)
        eligible[alignment,valid] = (np.max(abs(res), axis=-1) <= 2) & (abs(mass_res) <= 2+1e-12)
        parameters[alignment,valid] = values
    if max_error >= 1e-10:
        raise RuntimeError(f"SVD ratio check failed: {max_error}")
    best = np.unravel_index(loss.argmin(), loss.shape)
    return {
        "ratio": ratio, "valid_phase_count": int(valid.sum()),
        "max_svd_error": max_error, "eligible": eligible.sum(axis=(1,2,3)).tolist(),
        "best_loss": float(loss[best]), "best_angles": parameters[best].tolist(),
        "best_indices": [int(i) for i in best],
    }, loss, eligible


if __name__ == "__main__":
    summaries = []
    for offset in (0, -0.00090, 0.00090):
        summary, loss, eligible = section(0.0299+offset)
        if offset == 0:
            summary["samplers"] = {}
            for label, learn in (("rl", True), ("uniform", False)):
                runs = [PRIOR["search"](loss, eligible, seed, learn)
                        for seed in range(17601, 17613)]
                summary["samplers"][label] = {
                    "eligible_runs": sum(r["eligible"] for r in runs),
                    "median_loss": float(np.median([r["best_loss"] for r in runs])),
                    "runs": runs,
                }
        summaries.append(summary)
    print(json.dumps(summaries, indent=2))
