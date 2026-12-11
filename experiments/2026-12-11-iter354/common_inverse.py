"""Direct inverse, with common CKM equality built into the coordinates."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import runpy

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parents[1]
audit = runpy.run_path(str(ROOT/'2026-12-11-iter204/independent_audit.py'))
I, op = audit['INV'], (3,4.5,1/6)
S, G = I['SHARED'], I['CHECK']
source = json.loads((ROOT/'2026-12-11-iter317/output-splittings.txt').read_text(encoding='utf-8-sig'))[1]
target = source['target']
lo, span = I['LOW'][:5], I['HIGH'][:5]-I['LOW'][:5]
widths = np.r_[span[0]/2,2*G['ERROR_LOW'][2],2*G['ERROR_LOW'][0]]


def fit(pair):
    signs = pair[0]['signs']
    left = I['up_rotation'](signs)
    orientation = pair[0]['orientation']
    archived = np.array([a['physical'] for a in pair])

    def projector(ph):
        charged = S['blocks'](ph,op)[2]
        w = np.linalg.svd(charged)[0][:,:,1]
        return w[:,:,None]*w[:,None,:].conj()

    p0 = projector(archived)
    packed = np.array([np.r_[S['evaluate'](p[None,:],a,left,op)[0,[7,15,8]],p[:2]]
                       for a,p in enumerate(archived)])
    inputs = (packed-lo)/span
    def make_inputs(w):
        unit = np.array([np.r_[w[:2],w[2:5]],np.r_[w[:2],w[5:8]]])
        return np.c_[lo+span*unit,archived[:,5:]]

    def build(pts):
        return I['reconstruct'](pts,left,1)

    reconstructed,_,valid = build(np.c_[packed,archived[:,5:]])
    diff = reconstructed-archived
    diff[:,4] = np.angle(np.exp(1j*diff[:,4]))
    assert all(valid) and max(abs(diff).flat)<1e-8

    @lru_cache(maxsize=32)
    def evaluate(key):
        p,_,valid = build(make_inputs(key))
        a = projector(p)-p0
        residual = np.r_[a[:,0,1].real,a[:,0,1].imag]
        scores = np.array([S['evaluate'](p[i:i+1],i,left,op)[0] for i in range(2)])
        held = scores[:,13:16]-G['OBSERVED']
        gate = np.r_[scores[:,1:7].ravel(),-scores[:,1:7].ravel(),
                     (held/(2*G['ERROR_HIGH'])).ravel(),(-held/(2*G['ERROR_LOW'])).ravel(),p[:,2]/2]
        if not all(valid):
            gate = gate+100
        return p, residual, gate

    results = []
    for frac in [0,.5,1]:
        x0 = np.clip(np.r_[(1-frac)*inputs[0,:2]+frac*inputs[1,:2],inputs[0,2:],inputs[1,2:]],0,1)
        opt = minimize(lambda x:x[-1],np.r_[x0,max(evaluate(tuple(x0))[2])],method='SLSQP',
                       bounds=[(0,1)]*8+[(0,None)],constraints=[
                       {'type':'eq','fun':lambda x:evaluate(tuple(x[:8]))[1]},
                       {'type':'ineq','fun':lambda x:x[-1]-evaluate(tuple(x[:8]))[2]}],
                       options={'maxiter':160,'ftol':1e-12})
        p,_,gate = evaluate(tuple(opt.x[:8]))
        proj_error = float(np.max(abs(projector(p)-p0)))
        checked = [audit['forward_gate_and_determinant'](p[a],left,a,op,signs) for a in range(2)]
        neutrino = [audit['observe'](p[a:a+1],left,a,op) for a in range(2)]
        states = np.array([np.r_[n['delta_from_j_and_moduli_deg']-target['delta_deg'],n['mee_meV']-3,
                                 np.array(q['mixing_angles'])-[target['solar_sin2'],source['atmospheric_sin2'],source['reactor_sin2']]]
                           for n,q in zip(neutrino,checked)])
        ck = np.array([[q['ckm_modulus_us'],q['held_out_quark'][2],q['held_out_quark'][0]] for q in checked])
        c = ck[0]-ck[1]
        worst = max(*(q['independent_gate'] for q in checked),*list(p[:,2]/2))
        assert abs(worst-max(gate))<1e-8
        exact = bool(proj_error<1e-8 and max(abs(states).flat)<1e-7 and max(abs(c/widths))<1e-8 and
                     all(n['jpmns_orientation']==orientation for n in neutrino))
        results.append(dict(frac=frac,solver=bool(opt.success),message=opt.message,objective=worst,
                            full_gates=[q['independent_gate'] for q in checked],heavy=p[:,2].tolist(),
                            projectors_error=proj_error,CKM=ck.tolist(),raw_contrasts=c.tolist(),
                            neutrino_errors=states.tolist(),physical=p.tolist(),unit=opt.x[:8].tolist(),
                            exact=exact,feasible=bool(exact and worst<=1)))
    return {'signs':signs,'orientation':orientation,'attempts':results}


rows = [[t for t in source['trials'] if t['verified'] and t['alignment']==a] for a in (102,120)]
pairs = [p for p in product(*rows) if p[0]['signs']==p[1]['signs'] and p[0]['orientation']==p[1]['orientation']]
assert len(pairs)==2
print(json.dumps({'target':target,'reactor':source['reactor_sin2'],'paired':[fit(p) for p in pairs]},indent=2))
