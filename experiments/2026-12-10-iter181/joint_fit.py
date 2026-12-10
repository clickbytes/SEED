"""Fit the surviving operator and the CSD2 observables at common continuous inputs."""

import json
import runpy
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
QUARK = runpy.run_path(str(ROOT / "2026-12-10-iter173" / "su5_screen.py"))
PRIOR = runpy.run_path(str(ROOT / "2026-12-10-iter176" / "csd2_policy.py"))
LOW = np.array([0.2169, 0.2016, 0.0290, 0, 0])
HIGH = np.array([0.2241, 0.2148, 0.0308, 2*np.pi, 2*np.pi])
SIZE = 80


def evaluate(points, alignment, match_width=None, operator=(6, 2, 1.5)):
    down_proxy, tan_d, ratio, alpha, gamma = (LOW + (HIGH-LOW)*points[:,:5]).T
    r = np.tan(down_proxy)**2
    z, y, x = QUARK["entries"](r, tan_d/np.hypot(1, tan_d))
    cx, cy, cz = operator
    e12, e21, e22 = cy*y, cz*z, cx*x
    p = cy*cz
    if match_width is not None:
        factor = np.exp(match_width*(2*points[:,5]-1))
        e12, e21 = e12*factor, e21/factor
        assert np.max(abs(e12*e21-p*r)) < 1e-10
    q = QUARK["double_ratio"](e12**2+e21**2+e22**2, p, r)
    angle = 0.5*np.arctan2(2*e12*e22, e21**2+e22**2-e12**2)
    c, s = np.cos(angle), np.sin(angle)*np.exp(1j*gamma)
    a = np.array([0, 1, -1])
    b = np.array(((1, 0, 2), (1, 2, 0))[alignment])
    h = 6*(1+ratio)/np.sqrt(ratio) - 8*np.cos(alpha)
    epsilon = 8/(h+np.sqrt(h**2-400))
    m = np.outer(a, a) + (epsilon*np.exp(1j*alpha))[:, None, None]*np.outer(b, b)
    _, mass, vh = np.linalg.svd(m)
    u = vh.conj().swapaxes(-1,-2)[..., ::-1]
    e = c[:,None]*u[:,0] + s[:,None]*u[:,1]
    mu = -s.conj()[:,None]*u[:,0] + c[:,None]*u[:,1]
    reactor = abs(e[:,2])**2
    solar, atm = abs(e[:,1])**2/(1-reactor), abs(mu[:,2])**2/(1-reactor)
    mix = np.column_stack((solar, atm, reactor))
    k = np.sqrt(solar*(1-solar)*atm*(1-atm)*reactor)
    cos = (solar*atm+(1-solar)*(1-atm)*reactor-1/6)/(2*k)
    sin = (e[:,0]*mu[:,1]*e[:,1].conj()*mu[:,0].conj()).imag/(k*(1-reactor))
    phase = np.degrees(np.arctan2(abs(sin), cos))
    diagonal_row = np.column_stack((c.conj(), s.conj(), np.zeros_like(c)))
    m3 = np.sqrt(2.514e-3)
    mee = abs(np.einsum("ni,nij,nj->n", diagonal_row, m, diagonal_row)) * (m3/mass[:,0])
    terms_a, terms_b = abs(e[:,1])**2*m3*np.sqrt(ratio), reactor*m3
    charged = np.stack((np.zeros_like(x), e12, e21, e22), axis=-1).reshape(-1,2,2)
    e_masses = np.linalg.svd(charged, compute_uv=False)
    assert np.max(abs(r*e_masses[:,0]/e_masses[:,1]-q)) < 1e-10
    assert np.max(abs((mass[:,1]/mass[:,0])**2-ratio)) < 1e-10
    assert np.max(abs(cos*cos+sin*sin-1)) < 1e-9
    assert np.all((mee >= abs(terms_a-terms_b)-1e-10) & (mee <= terms_a+terms_b+1e-10))
    gate = np.max(abs((mix-PRIOR["TARGET"][:3])/(2*PRIOR["WIDTH"][:3])), axis=1)
    gate = np.maximum(gate, abs(q-10.58)/0.33)
    gate = np.where((epsilon >= 0.06) & (epsilon <= 0.20), gate, 100)
    return np.column_stack((gate, phase, 1000*mee, q, mix, np.degrees(angle), epsilon))


def optimize(alignment, seed, column=0, sign=1, match_width=None, target=None,
             fixed_gamma=None, gamma_distance=False):
    rng = np.random.default_rng(seed)
    dimensions = 5 if match_width is None else 6
    if fixed_gamma is not None:
        dimensions -= 1
    current = rng.uniform(size=(SIZE, dimensions))

    def full_coordinates(points):
        if fixed_gamma is None:
            return points
        return np.insert(points,4,fixed_gamma/(2*np.pi),axis=1)

    def rank(data, points):
        if gamma_distance:
            phase = points[:,4]
            distance = np.minimum.reduce((phase,abs(phase-0.5),1-phase))*360
            return np.where(data[:,0] <= 1, distance, 1000+data[:,0])
        if column == 0:
            return data[:,0]
        objective = sign*data[:,column] if target is None else (data[:,column]-target)**2
        return np.where(data[:,0] <= 1, objective, 1000+data[:,0])

    data = evaluate(full_coordinates(current), alignment, match_width)
    target_rows = np.arange(SIZE)[:,None]
    for _ in range(180):
        order = rng.permutation(SIZE)
        positions = order.argsort()[:,None]
        offsets = rng.choice(np.arange(1,SIZE), 3, replace=False)
        a, b, c = current[order[(positions+offsets) % SIZE]].transpose(1,0,2)
        mutant = np.clip(a+0.7*(b-c), 0, 1)
        crossover = rng.random(current.shape) < 0.85
        crossover[target_rows[:,0],rng.integers(dimensions,size=SIZE)] = True
        trial = np.where(crossover, mutant, current)
        evaluated = evaluate(full_coordinates(trial), alignment, match_width)
        improves = rank(evaluated, trial) <= rank(data, current)
        current[improves] = trial[improves]
        data[improves] = evaluated[improves]
    index = rank(data, current).argmin()
    chosen = full_coordinates(current)[index]
    result = {"seed": seed, "inputs": (LOW+(HIGH-LOW)*chosen[:5]).tolist(),
            "gate": data[index,0], "folded_delta": data[index,1], "mee_meV": data[index,2],
            "Q": data[index,3], "squared_sines": data[index,4:7].tolist(),
            "charged_angle": data[index,7], "epsilon": data[index,8]}
    if match_width is not None:
        result["eta"] = match_width*(2*chosen[5]-1)
    return result


if __name__ == "__main__":
    results = {}
    for alignment, name in enumerate(("102", "120")):
        seeds = range(18101,18105)
        runs = [optimize(alignment, seed) for seed in seeds]
        extrema = {}
        if any(run["gate"] <= 1 for run in runs):
            for label, col in (("folded_delta",1), ("mee_meV",2)):
                for side, sign in (("min",1), ("max",-1)):
                    trials = [optimize(alignment, seed, col, sign) for seed in seeds]
                    feasible = [run for run in trials if run["gate"] <= 1]
                    extrema[f"{label}_{side}"] = min(feasible, key=lambda x: sign*x[label])
        results[name] = {"fits": runs, "extrema": extrema}
    print(json.dumps(results, indent=2))
