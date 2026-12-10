"""Profile lepton predictions of the feasible shared vectorlike configurations."""

import json
import runpy
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
INVERSE = runpy.run_path(str(ROOT / "2026-12-11-iter198" / "inverse_factor.py"))
PAST = json.loads((ROOT / "2026-12-11-iter199" / "output-catalogue.txt").read_text())


def held_out(points,left,alignment,operator,lepton_phase=None):
    _,down,lepton,_ = INVERSE["SHARED"]["blocks"](points,operator,lepton_phase)
    wd = np.linalg.svd(down)[0][:,:,::-1]
    we = np.linalg.svd(lepton)[0][:,:,::-1]
    d_left = np.zeros((len(points),3,3),dtype=complex)
    d_left[:,:2,:2],d_left[:,2,2] = wd,1
    ckm = left.conj().T @ d_left
    jq = (ckm[:,0,0]*ckm[:,1,1]*ckm[:,0,1].conj()*ckm[:,1,0].conj()).imag
    orientation = np.where(jq>=0,1,-1)
    ratio,alpha = points[:,5:].T
    h = 6*(1+ratio)/np.sqrt(ratio)-8*np.cos(alpha)
    eps = 8/(h+np.sqrt(h*h-400))
    a = np.array([0,1,-1])
    b = np.array(((1,0,2),(1,2,0))[alignment])
    matrix = np.outer(a,a)+(eps*np.exp(1j*alpha))[:,None,None]*np.outer(b,b)
    _,mass,vh = np.linalg.svd(matrix)
    u = vh.conj().swapaxes(-1,-2)[...,::-1]
    assert np.max(abs(abs(u[:,2,0])**2-1/6)) < 1e-10
    correction = we.conj().swapaxes(-1,-2)
    e,mu = (correction @ u[:,:2]).transpose(1,0,2)
    z = abs(e[:,2])**2
    x,y = abs(e[:,1])**2/(1-z),abs(mu[:,2])**2/(1-z)
    k = np.sqrt(x*(1-x)*y*(1-y)*z)
    cos = (x*y+(1-x)*(1-y)*z-1/6)/(2*k)
    sin = orientation*(e[:,0]*mu[:,1]*e[:,1].conj()*mu[:,0].conj()).imag/(k*(1-z))
    np.testing.assert_allclose(sin*sin+cos*cos,1,rtol=0,atol=1e-9)
    delta = np.degrees(np.arctan2(sin,cos)) % 360
    row = correction[:,0].conj()
    m3 = np.sqrt(2.514e-3)
    mass_ee = abs(np.einsum("ni,nij,nj->n",row,matrix[:,:2,:2],row))*m3/mass[:,0]
    p,q = abs(e[:,1])**2*m3*np.sqrt(ratio),z*m3
    assert np.all((mass_ee>=abs(p-q)-1e-10)&(mass_ee<=p+q+1e-10))
    return np.column_stack((delta,1000*mass_ee,jq))


def profile(component):
    left = INVERSE["up_rotation"](component["signs"])
    alignment = int(component["alignment"]=="120")
    mirror,op = component["mirror"],component["operator"]
    best = min(component["fits"],key=lambda row:row["score"])
    assert best["score"]<=1
    lo,hi = INVERSE["LOW"],INVERSE["HIGH"]
    anchor = (np.array(best["conditioned_inputs"])-lo)/(hi-lo)
    results = {}
    for column,half in ((0,0),(0,1),(1,None)):
        for side in (-1,1):
            def rank(model,values,gate):
                prediction = held_out(model,left,alignment,op)
                inside = gate<=1
                if half is not None:
                    inside &= (prediction[:,0]>=180)==bool(half)
                return np.where(inside,side*prediction[:,column],1000+gate)

            fits = [INVERSE["fit"](left,alignment,mirror,seed,op,anchor,rank)
                    for seed in range(20001,20005)]
            for fit in fits:
                fit["lepton"] = held_out(np.array([fit["physical_inputs"]]),left,alignment,op)[0].tolist()
            valid = [fit for fit in fits if fit["score"]<=1 and
                     (half is None or (fit["lepton"][0]>=180)==bool(half))]
            key = f"{column}_{half}_{'min' if side==1 else 'max'}"
            results[key] = min(valid,key=lambda r:side*r["lepton"][column]) if valid else None
    return {"signs":component["signs"],"alignment":component["alignment"],
            "operator":op,"mirror":mirror,"extrema":results}


if __name__ == "__main__":
    print(json.dumps([profile(c) for c in PAST["refinements"]],indent=2))
