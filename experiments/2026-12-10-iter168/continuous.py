"""Screen the closed continuous suppression range of the iteration-166 decoder."""

import json
import sys
from functools import lru_cache
from itertools import product
from pathlib import Path

import numpy as np

PREVIOUS = Path(__file__).resolve().parents[1] / "2026-12-10-iter166"
sys.path.insert(0, str(PREVIOUS))
from flavour_rl import CENTRAL_ANGLES, CENTRAL_MASSES, adjacent_ratios, mixing_coordinates, observables

FOURIER = np.exp(2j*np.pi*np.outer(np.arange(3), np.arange(3))/3) / np.sqrt(3)
EDGES = np.linspace(np.log(.16), np.log(.32), 129)
SLACK = 1e-8


def matrix(charges, t, down):
    a,b,i,j = charges
    exponents = np.add.outer([a+b,b,0], [i+j,j,0])
    return np.exp(t*exponents) * (FOURIER.conj() if down else FOURIER)


@lru_cache(maxsize=32768)
def centre(charges, interval, down):
    t = sum(interval)/2
    h = (interval[1]-interval[0])/2
    left, singular, _ = np.linalg.svd(matrix(charges, t, down))
    ratios = adjacent_ratios(singular[::-1])
    a,b,i,j = charges
    mass_bound = (a+b+i+j)*h
    r = max(ratios)*np.exp(mass_bound)
    column_bound = np.inf
    if r < 1:
        column_bound = np.sqrt(2)*((1+r*r)*(a+b)+2*r*(i+j))*h/(1-r*r)
    return np.log(ratios), left[:, ::-1], mass_bound, column_bound


def check_bounds():
    rng = np.random.default_rng(16801)
    for _ in range(100):
        down = bool(rng.integers(2))
        charges = (rng.integers(1,3), rng.integers(1,3), rng.integers(0 if down else 1,3 if down else 5),
                   rng.integers(0,3 if down else 4))
        n = rng.integers(128)
        interval = EDGES[n], EDGES[n+1]
        logmass, base, drift, column = centre(charges, interval, down)
        for endpoint in interval:
            logend, rotated, _, _ = centre(charges, (endpoint, endpoint), down)
            assert max(abs(logend-logmass)) <= drift + SLACK
            overlap = abs(np.sum(base.conj()*rotated, axis=0))
            distance = np.sqrt(np.maximum(0, 2-2*overlap))
            assert max(distance) <= column + SLACK


def contains_mass(cell, target, tolerance):
    logmass, _, drift, _ = cell
    return np.all(abs(logmass-target) <= tolerance+drift+SLACK)


def candidates(a, b, down, target, tolerance):
    cells = []
    gaps = product(range(3),range(3)) if down else product(range(1,5),range(4))
    for i, j in gaps:
        key = (a,b,i,j)
        for interval in zip(EDGES[:-1],EDGES[1:]):
            if contains_mass(centre(key, interval, down), target, tolerance):
                cells.append((key,interval))
    return cells


def classify(up, down, phase, target, tol):
    u = centre(*up, False)
    d = centre(*down, True)
    if not contains_mass(u, target[:2], tol[:2]) or not contains_mass(d, target[2:4], tol[2:4]):
        return "pruned"
    rotation = u[1].conj().T @ (phase[:, None]*d[1])
    sines = mixing_coordinates(rotation)[:2]
    logvalues = np.r_[u[0],d[0],np.log(np.maximum(sines,np.finfo(float).tiny))]
    if np.all(abs(logvalues-target) <= tol):
        return "witness"
    drift = u[3] + d[3] + SLACK
    moduli = abs(rotation[[0,1,0],[1,2,2]])
    lo, hi = np.maximum(0,moduli-drift), np.minimum(1,moduli+drift)
    c13lo, c13hi = np.sqrt(1-hi[2]**2), np.sqrt(1-lo[2]**2)
    # Cross multiplication also covers intervals containing c13=0.
    if np.any(lo[:2] > np.exp(target[4:]+tol[4:])*c13hi+SLACK):
        return "pruned"
    if np.any(hi[:2] < np.exp(target[4:]-tol[4:])*c13lo-SLACK):
        return "pruned"
    return "bisect"


def main():
    check_bounds()
    widths = np.array(json.loads((PREVIOUS/"output-rl.txt").read_text())["log_widths"])
    target = np.log(np.r_[adjacent_ratios(CENTRAL_MASSES).ravel(), CENTRAL_ANGLES[:2]])
    tol = 3*widths
    record = dict(endpoint_controls=100, mass_cells=0, surviving_sectors=[], initial_rectangles=0,
                  tested=0, pruned=0, bisections=0, max_depth=0)
    for a,b in product((1,2), repeat=2):
        ups = candidates(a,b,False,target[:2],tol[:2])
        downs = candidates(a,b,True,target[2:4],tol[2:4])
        record["mass_cells"] += (16+9)*128
        record["surviving_sectors"].append(dict(a=a,b=b,up=len(ups),down=len(downs)))
        record["initial_rectangles"] += 2*len(ups)*len(downs)
        for up, down, phi in product(ups,downs,(0,np.pi/2)):
            phase = np.array([1,np.exp(1j*phi),1])
            stack = [(up,down,0)]
            while stack:
                up_cell, down_cell, depth = stack.pop()
                record["tested"] += 1
                record["max_depth"] = max(depth, record["max_depth"])
                verdict = classify(up_cell,down_cell,phase,target,tol)
                if verdict == "witness":
                    tu, td = np.mean(up_cell[1]), np.mean(down_cell[1])
                    result = observables(matrix(up_cell[0],tu,False),
                                         phase[:,None]*matrix(down_cell[0],td,True))
                    discrepancy = (np.log(result[:6])-target)/widths
                    assert max(abs(discrepancy)) <= 3
                    return dict(**record, outcome="witness", up=up_cell[0], down=down_cell[0],
                                p=np.exp(tu), q=np.exp(td), phase=phi, residuals=discrepancy.tolist())
                if verdict == "pruned":
                    record["pruned"] += 1
                if record["tested"] >= 300000 or (verdict=="bisect" and depth>=32):
                    return dict(**record, outcome="inconclusive", at_box=[up_cell,down_cell])
                if verdict == "pruned":
                    continue
                record["bisections"] += 1
                ukey, (ul, uh) = up_cell
                dkey, (dl, dh) = down_cell
                if uh-ul >= dh-dl:
                    mid = (ul+uh)/2
                    stack.extend([((ukey,(mid,uh)),down_cell,depth+1),((ukey,(ul,mid)),down_cell,depth+1)])
                else:
                    mid = (dl+dh)/2
                    stack.extend([(up_cell,(dkey,(mid,dh)),depth+1),(up_cell,(dkey,(dl,mid)),depth+1)])
    return dict(**record, outcome="numerically excluded")


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, allow_nan=False))
