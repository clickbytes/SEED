"""Fit the literal high-scale quark texture and perform one-loop SM transport."""

import json
import math
import runpy
from itertools import product
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
TEXTURE = runpy.run_path(str(ROOT / "2026-12-10-iter190" / "literal_texture.py"))
ENTRIES = runpy.run_path(str(ROOT / "2026-12-10-iter173" / "su5_screen.py"))["entries"]
MZ = 91.1876
GAUGE = np.array([0.461228,0.65096,1.2123])
G_COEFF = np.array([[17/20,9/4,8],[1/4,9/4,8],[9/4,9/4,0]])
B_COEFF = np.array([41/10,-19/6,-7])
LOOP = 16*np.pi**2
LEPTON = np.array([2.77713e-6,5.85042e-4,9.9378e-3])
TARGET = np.r_[TEXTURE["PRIOR"]["CENTRE"], TEXTURE["YUKAWA"], [1.54e-5,3.06e-4,1.630e-2]]
IDENTITY = np.eye(3)


def build(values, leptons, signs):
    up, sd = TEXTURE["decode"](values[None,:3],values[None,3:6],signs,return_texture=True)
    z,y,x = ENTRIES(values[6]/values[7],sd[0])
    down = np.array([[0,z,0],[y,x,0],[0,0,values[8]/values[7]]])*values[7]
    return np.stack((up[0],down,np.diag(leptons)))


def beta(state,t):
    gauge_sq = GAUGE**2/(1-2*GAUGE**2*B_COEFF*t/LOOP)
    hu,hd,he = state @ state.conj().swapaxes(-1,-2)
    trace = np.trace(3*hu+3*hd+he).real
    scalar = (trace-G_COEFF@gauge_sq)[:,None,None]*IDENTITY
    flavour = 1.5*np.stack((hu-hd,hd-hu,he))
    return ((scalar+flavour) @ state)/LOOP


def transport(initial,t0,t1,steps):
    point = initial.copy()
    h = (t1-t0)/steps
    for i in range(steps):
        t = t0+i*h
        k1 = beta(point,t)
        k2 = beta(point+h*k1/2,t+h/2)
        k3 = beta(point+h*k2/2,t+h/2)
        k4 = beta(point+h*k3,t+h)
        point += h*(k1+2*k2+2*k3+k4)/6
    return point


def observables(state):
    left,values,_ = np.linalg.svd(state)
    up,down = left[:2,:,::-1]
    v = up.conj().T @ down
    j = (v[0,0]*v[1,1]*v[0,1].conj()*v[1,0].conj()).imag
    if j<0:
        v = v.conj()
    alpha = np.angle(-v[2,0]*v[2,2].conj()/(v[0,0]*v[0,2].conj()),deg=True)
    outputs = np.r_[abs(v[(0,0,1),(1,2,2)]),values[0,::-1],values[1,::-1]]
    return outputs,float(alpha),values[2,::-1]


def shoot(scale,signs,steps,initial=None,target=TARGET):
    t = math.log(scale/MZ)
    low = build(target,LEPTON,signs)
    up = transport(low,0,t,steps)
    guess,_,leptons = observables(up)
    values = np.log(guess if initial is None else initial)

    def residual(log_value):
        high = build(np.exp(log_value),leptons,signs)
        state = transport(high,t,0,steps)
        fitted,alpha,leptons_low = observables(state)
        return np.log(fitted/target),state,alpha,leptons_low

    for _ in range(8):
        error,state,alpha,leptons_low = residual(values)
        if np.max(abs(error))<1e-8:
            break
        basis = np.eye(9)*1e-5
        jacobian = np.stack([(residual(values+shift)[0]-error)/1e-5 for shift in basis],axis=1)
        values -= np.linalg.solve(jacobian,error)
    assert np.max(abs(np.expm1(error)))<1e-7
    recovered = transport(up,t,0,steps)
    roundtrip = float(np.max(abs(recovered-low)))
    assert roundtrip<1e-8
    return np.exp(values),{
        "alpha":alpha,"shift":alpha-observables(low)[1],
        "max_relative_fit_error":float(np.max(abs(np.expm1(error)))),
        "max_relative_lepton_drift":float(np.max(abs(leptons_low/LEPTON-1))),
        "low_up_13_abs":float(abs(state[0,0,2])),
        "roundtrip_max_absolute_yukawa":roundtrip,
    }


if __name__ == "__main__":
    rows = []
    for scale in (1e12,1e16):
        for signs in product((1,-1),repeat=2):
            high,coarse = shoot(scale,signs,128)
            high,fine = shoot(scale,signs,256,high)
            difference = abs(fine["alpha"]-coarse["alpha"])
            assert difference<0.001
            rows.append({"scale":scale,"signs":signs,"step_difference_alpha":difference,
                         "high_fitted_inputs":high.tolist(),**fine})
    print(json.dumps(rows,indent=2))
