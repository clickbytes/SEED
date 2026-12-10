"""Fit the tree-level shared Nelson–Barr projection coupled to CSD2."""

import json
import runpy
from pathlib import Path

import numpy as np


ROOT = Path(__file__).parent.parent
FIT = runpy.run_path(str(ROOT / "2026-12-10-iter181" / "joint_fit.py"))
UP_MODEL = runpy.run_path(str(ROOT / "2026-12-10-iter190" / "literal_texture.py"))
CKM_CENTRE = UP_MODEL["PRIOR"]["CENTRE"]
CKM_WIDTH = UP_MODEL["PRIOR"]["WIDTH"]
UP, _ = UP_MODEL["decode"](CKM_CENTRE[None,:],
                           UP_MODEL["YUKAWA"][None,:],(1,1),return_texture=True)
UP_LEFT = np.linalg.svd(UP[0])[0][:,::-1]
LOW = np.array([0.13,0.13,0,0,0,0.0290,0])
HIGH = np.array([0.42,0.42,2,np.pi/2,2*np.pi,0.0308,2*np.pi])
SIZE = 80


def blocks(values,operator=(6,2,1.5),lepton_phase=None):
    y,z,r,beta,phase,_,_ = values.T
    direction = np.column_stack((np.cos(beta),np.sin(beta)*np.exp(1j*phase)))
    projector = direction.conj()[:,:,None]*direction[:,None,:]
    factor = np.eye(2)-(1-1/np.hypot(1,r))[:,None,None]*projector
    zero,one = np.zeros_like(y),np.ones_like(y)
    down = np.stack((zero,z,y,one),axis=-1).reshape(-1,2,2)
    cx,cy,cz = operator
    lepton = np.stack((zero,cy*y,cz*z,cx*one),axis=-1).reshape(-1,2,2)
    effective_lepton = factor.swapaxes(-1,-2) @ lepton
    if lepton_phase is not None:
        effective_lepton[:,0] *= np.exp(1j*lepton_phase)[:,None]
    return down,down @ factor,effective_lepton,r[:,None]*direction


def control():
    rng = np.random.default_rng(19600)
    dims = LOW+(HIGH-LOW)*rng.random((4096,7))
    down,light,_,mixing = blocks(dims)
    full = np.zeros((len(dims),3,3),dtype=complex)
    full[:,:2,:2],full[:,2,:2],full[:,2,2] = down,1e4*mixing,1e4
    expected = np.linalg.det(down)*1e4
    np.testing.assert_allclose(np.linalg.det(full),expected,rtol=1e-12,atol=1e-12)
    determinant = np.linalg.det(full)*np.linalg.det(UP[0])
    assert np.all(determinant.real>0)
    assert np.max(abs(np.angle(determinant))) < 1e-12
    exact = np.linalg.svd(full,compute_uv=False)[:,1:]
    approximate = np.linalg.svd(light,compute_uv=False)
    discrepancy = np.max(abs(exact/approximate-1))
    assert discrepancy < 1e-6
    dims[:,2] = 0
    real,light,lepton,_ = blocks(dims)
    assert np.max(abs(real-light)) < 1e-12
    assert np.max(abs(lepton.imag)) < 1e-12
    return float(discrepancy)


def evaluate(points,alignment,up_left=UP_LEFT,operator=(6,2,1.5),lepton_phase=None):
    _,down,lepton,_ = blocks(points,operator,lepton_phase)
    wd,md,_ = np.linalg.svd(down)
    we,me,_ = np.linalg.svd(lepton)
    down_left = np.zeros((len(points),3,3),dtype=complex)
    down_left[:,:2,:2],down_left[:,2,2] = wd[:,:,::-1],1
    ckm = up_left.conj().T @ down_left
    assert np.max(abs(ckm @ ckm.conj().swapaxes(-1,-2)-np.eye(3))) < 1e-10
    np.testing.assert_allclose(abs(ckm[:,(0,1),2]),
                               np.broadcast_to(CKM_CENTRE[1:],(len(points),2)),
                               atol=1e-10,rtol=0)
    r_d = md[:,1]/md[:,0]
    q = r_d*me[:,0]/me[:,1]
    ratio,alpha = points[:,5:].T
    h = 6*(1+ratio)/np.sqrt(ratio)-8*np.cos(alpha)
    eps = 8/(h+np.sqrt(h*h-400))
    a = np.array([0,1,-1])
    b = np.array(((1,0,2),(1,2,0))[alignment])
    m = np.outer(a,a)+(eps*np.exp(1j*alpha))[:,None,None]*np.outer(b,b)
    _,mn,vh = np.linalg.svd(m)
    assert np.max(abs((mn[:,1]/mn[:,0])**2-ratio)) < 1e-10
    nu = vh.conj().swapaxes(-1,-2)[...,::-1]
    pmns = we[:,:,::-1].conj().swapaxes(-1,-2) @ nu[:,:2]
    e3 = abs(pmns[:,0,2])**2
    angles = np.column_stack((abs(pmns[:,0,1])**2/(1-e3),abs(pmns[:,1,2])**2/(1-e3),e3))
    targets = FIT["PRIOR"]["TARGET"][:3]
    widths = FIT["PRIOR"]["WIDTH"][:3]
    lo,hi = np.tan(np.array([0.2169,0.2241]))**2
    k = abs(ckm[:,0,1])
    deviations = np.column_stack(((k-CKM_CENTRE[0])/(3*CKM_WIDTH[0]),
                                  (r_d-(hi+lo)/2)/((hi-lo)/2),(q-10.58)/0.33,
                                  (angles-targets)/(2*widths)))
    gate = abs(deviations).max(axis=1)
    gate = np.where((eps>=0.06)&(eps<=0.20),gate,1000)
    ud,_,ub = ckm[:,0].T
    cd,_,cb = ckm[:,1].T
    td,ts,tb = ckm[:,2].T
    gamma = abs(np.angle(-ud*ub.conj()/(cd*cb.conj()),deg=True))
    alpha_q = abs(np.angle(-td*tb.conj()/(ud*ub.conj()),deg=True))
    return np.column_stack((gate,deviations,k,r_d,q,angles,alpha_q,gamma,abs(td/ts)))


def fit(alignment,seed,up_left=UP_LEFT,objective=None,anchor=None):
    rng = np.random.default_rng(seed)
    population = rng.random((SIZE,7))
    if anchor is not None:
        normalized = (np.asarray(anchor)-LOW)/(HIGH-LOW)
        population[0] = normalized
        population[1:12] = np.clip(normalized+rng.normal(0,0.06,(11,7)),0,1)

    def evaluate_unit(x):
        return evaluate(LOW+(HIGH-LOW)*x,alignment,up_left)

    def rank(data):
        return data[:,0] if objective is None else objective(data)

    values = evaluate_unit(population)
    for _ in range(240):
        order = rng.permutation(SIZE)
        positions = order.argsort()[:,None]
        offsets = rng.choice(np.arange(1,SIZE),3,replace=False)
        a,b,c = population[order[(positions+offsets)%SIZE]].transpose(1,0,2)
        donor = np.clip(a+0.70*(b-c),0,1)
        crossover = rng.random(population.shape)<0.85
        crossover[np.arange(SIZE),rng.integers(7,size=SIZE)] = True
        trial = np.where(crossover,donor,population)
        trial_values = evaluate_unit(trial)
        win = rank(trial_values) <= rank(values)
        population[win],values[win] = trial[win],trial_values[win]
    best = rank(values).argmin()
    return {"seed":seed,"inputs":(LOW+(HIGH-LOW)*population[best]).tolist(),
            "gate":values[best,0],"scaled_residuals":values[best,1:7].tolist(),
            "fit":values[best,7:13].tolist(),"held_out":values[best,13:].tolist()}


if __name__ == "__main__":
    error = control()
    rows = {name:[fit(i,seed) for seed in range(19601,19605)]
            for i,name in enumerate(("102","120"))}
    print(json.dumps({"max_schur_relative_error":error,"fits":rows},indent=2))
