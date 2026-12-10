"""Reproduce the reverse CKM and rank-one factor reconstruction."""

import json
import runpy
from itertools import product
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
CHECK = runpy.run_path(str(ROOT / "2026-12-11-iter197" / "joint_quark.py"))
SHARED = CHECK["SHARED"]
UP = SHARED["UP_MODEL"]
K0 = SHARED["CKM_CENTRE"][0]
DK = 3*SHARED["CKM_WIDTH"][0]
DR = 2*np.hypot(0.001,0.003)
RD = np.tan([0.2169,0.2241])**2
LOW = np.array([K0-DK,0.207-DR,RD[0],0.13,0.13,0.0290,0])
HIGH = np.array([K0+DK,0.207+DR,RD[1],0.42,0.42,0.0308,2*np.pi])
SIZE = 80


def up_rotation(signs):
    texture,_ = UP["decode"](SHARED["CKM_CENTRE"][None,:],UP["YUKAWA"][None,:],signs,
                             return_texture=True)
    ph = UP["PHASE"]
    real = ph[:,None]*texture[0]*ph[None,:]
    np.testing.assert_allclose(real.imag,0,atol=1e-12)
    spectrum,ortho = np.linalg.eigh(real.real)
    ortho = ortho[:,np.argsort(abs(spectrum))]
    return ph.conj()[:,None]*ortho


def reconstruct(points, up_left, mirror):
    k,r_ckm,r_down,y,z,r_nu,alpha = points.T
    ckm = up_left.conj().T
    a,b = ckm[:,0].imag,ckm[:,1].real
    coeff = np.array([[a[0]**2-b[0]**2,-2*a[0]*b[0]],
                      [b[2]**2-a[2]**2,2*a[2]*b[2]]])
    td2 = (a[2]**2+b[2]**2)*r_ckm**2/(1+r_ckm**2)
    s2,x = np.linalg.solve(coeff,np.stack((k*k-b[0]**2,td2-a[2]**2)))
    valid = (s2>0)&(s2<1)&(x*x<=s2*(1-s2))
    # Clipping permits vectorized reconstruction of rejected rows.
    s2 = np.clip(s2,1e-12,1-1e-12)
    sin = np.clip(x/np.sqrt(s2*(1-s2)),-1,1)
    phase = mirror*np.sqrt(1-sin*sin)+1j*sin
    s,c = np.sqrt(s2),np.sqrt(1-s2)
    u = np.stack((c,s*phase,-s*phase.conj(),c),axis=-1).reshape(-1,2,2)
    hermitian = (u*np.column_stack((r_down*r_down,np.ones_like(r_down)))[:,None,:]) @ u.conj().swapaxes(-1,-2)
    inv = np.stack((-1/(y*z),1/y,1/z,np.zeros_like(y)),axis=-1).reshape(-1,2,2)
    gram = inv @ hermitian @ inv.swapaxes(-1,-2)
    eig,vectors = np.linalg.eigh(gram)
    ratio = eig[:,0]/eig[:,1]
    r = np.sqrt(np.maximum(0,1/ratio-1))
    first,second = vectors[:,:,0].T
    beta = np.arctan2(abs(second),abs(first))
    phi = np.angle(first*second.conj()) % (2*np.pi)
    model = np.column_stack((y,z,r,beta,phi,r_nu,alpha))
    return model,valid&(r<=2),valid


def evaluate(points,up_left,alignment,mirror,operator=(6,2,1.5),lepton_phase=None):
    physical = LOW+(HIGH-LOW)*points
    model,valid,mixing_valid = reconstruct(physical,up_left,mirror)
    scored = SHARED["evaluate"](model,alignment,up_left,operator,lepton_phase)
    residual = abs(scored[:,[7,15,8]]-physical[:,:3])
    assert np.max(residual[mixing_valid],initial=0)<1e-10
    joint = CHECK["joint"](scored)
    return np.where(valid,joint,1000+model[:,2]),model,scored


def fit(up_left,alignment,mirror,seed,operator=(6,2,1.5),anchor=None,ranker=None):
    rng = np.random.default_rng(seed)
    current = rng.random((SIZE,7))
    if anchor is not None:
        current[0] = anchor
        current[1:12] = np.clip(anchor+rng.normal(0,0.06,(11,7)),0,1)
    score,model,values = evaluate(current,up_left,alignment,mirror,operator)
    ranked = score.copy() if ranker is None else ranker(model,values,score)
    for _ in range(240):
        order = rng.permutation(SIZE)
        position = order.argsort()[:,None]
        offset = rng.choice(np.arange(1,SIZE),3,replace=False)
        a,b,c = current[order[(position+offset)%SIZE]].transpose(1,0,2)
        donor = np.clip(a+0.70*(b-c),0,1)
        crossover = rng.random(current.shape)<0.85
        crossover[np.arange(SIZE),rng.integers(7,size=SIZE)] = True
        trial = np.where(crossover,donor,current)
        next_score,next_model,next_values = evaluate(trial,up_left,alignment,mirror,operator)
        next_rank = next_score if ranker is None else ranker(next_model,next_values,next_score)
        better = next_rank <= ranked
        current[better],score[better] = trial[better],next_score[better]
        model[better],values[better] = next_model[better],next_values[better]
        ranked[better] = next_rank[better]
    index = ranked.argmin()
    return {"seed":seed,"score":float(score[index]),"original_gate":float(values[index,0]),
            "conditioned_inputs":(LOW+(HIGH-LOW)*current[index]).tolist(),
            "physical_inputs":model[index].tolist(),"held_out":values[index,13:].tolist(),
            "scaled_original_residuals":values[index,1:7].tolist()}


if __name__ == "__main__":
    results = []
    for signs in product((1,-1),repeat=2):
        up_left = up_rotation(signs)
        for alignment,mirror in product((0,1),(-1,1)):
            runs = [fit(up_left,alignment,mirror,seed) for seed in range(19801,19805)]
            results.append({"signs":signs,"alignment":("102","120")[alignment],"mirror":mirror,
                            "runs":runs})
    print(json.dumps(results,indent=2))
