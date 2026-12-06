"""Iteration 30: Moseley free-shift profile with sourced K-alpha energies (xraydb)."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

D = json.loads((Path(__file__).resolve().parents[2] / "data/xray/kalpha-energies.json").read_text(encoding="utf-8"))["elements"]
Z = np.array(sorted(int(k) for k in D), dtype=float)
a1 = np.array([D[str(int(z))]["Ka1_eV"] for z in Z]) / 1000
a2 = np.array([D[str(int(z))]["Ka2_eV"] for z in Z]) / 1000
w1 = np.array([D[str(int(z))]["w1"] for z in Z]); w2 = np.array([D[str(int(z))]["w2"] for z in Z])
mean = (a1 * w1 + a2 * w2) / (w1 + w2)


def fit(x, y, sgrid=np.arange(0, 2.0, 0.005), pgrid=np.arange(1.9, 2.3, 0.005)):
    ly = np.log(y); best = (9, 0, 0)
    for s in sgrid:
        lx = np.log(x - s)
        for p in pgrid:
            r = ly - p * lx
            rms = np.sqrt(np.mean((r - r.mean()) ** 2))
            if rms < best[0]:
                best = (rms, s, p)
    return best


def rms_at(x, y, s, p):
    r = np.log(y) - p * np.log(x - s)
    return float(np.sqrt(np.mean((r - r.mean()) ** 2)))


for name, E in (("K-alpha1", a1), ("weighted K-alpha", mean)):
    noise = float(np.sqrt(np.mean(((0.00005 / E) / np.sqrt(3)) ** 2)))
    rms, s, p = fit(Z, E)
    print(f"{name}: rounding noise {noise:.4%}; best s = {s:.3f}, p = {p:.3f}, rms {rms:.3%} = {rms / noise:.1f} x noise")
    print(f"   textbook (1, 2): rms {rms_at(Z, E, 1, 2):.3%} = {rms_at(Z, E, 1, 2) / noise:.1f} x noise;   recalled-data pair (0.31, 2.07): rms {rms_at(Z, E, 0.31, 2.07):.3%} = {rms_at(Z, E, 0.31, 2.07) / noise:.1f} x noise")
    print(f"   p fixed at 2: best s = {min(((rms_at(Z, E, s_, 2), s_) for s_ in np.arange(0, 2, 0.005)))[1]:.3f}")
