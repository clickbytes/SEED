"""Finite operator catalogue coverage before common-CKM pairing."""
from itertools import product
from pathlib import Path
import json
import runpy

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
arch = json.loads((ROOT/'2026-12-11-iter317/output-splittings.txt').read_text(encoding='utf-8-sig'))[1]
cat = runpy.run_path(str(ROOT/'2026-12-10-iter185/profiled_policy.py'))['representatives']()
K = runpy.run_path(str(ROOT/'2026-12-11-iter289/charged_curve.py'))
K['solve'].__globals__.update(atm=arch['atmospheric_sin2'],reactor=arch['reactor_sin2'])
B,C,I,S,G = (K[k] for k in ('B','C','INV','SHARED','JOINT'))
ops = [tuple(x) for x in cat]
anchors = [q['unit'] for q in arch['trials'] if q['verified']]
cloud = np.r_[np.random.default_rng(366405).random((128,4)),np.array(anchors)]
kin = arch['target']


def screen(a,op,s,o):
    P,alpha = K['desired'](kin,a,o)
    left = I['up_rotation'](s)
    ph = B['recover'](cloud,op,P,alpha,kin['r'])
    score = S['evaluate'](ph,a,left,op)
    _,down,_,_ = S['blocks'](ph,op)
    d = np.tile(np.eye(3,dtype=complex),(len(ph),1,1))
    d[:,:2,:2] = np.linalg.svd(down)[0][:,:,::-1]
    V = left.conj().T@d
    j = o*np.imag(V[:,0,0]*V[:,1,1]*V[:,0,1].conj()*V[:,1,0].conj())/.00003
    vals = np.c_[score[:,[7,15,8]],ph[:,0],score[:,9],ph[:,5],ph[:,6]]
    u = ((vals-C['LOW'])/(C['HIGH']-C['LOW']))[:,:5]
    loss = np.maximum(G['joint'](score),ph[:,2]/2)
    penalty = np.maximum(0,-np.c_[u,1-u,j].min(axis=1))
    rank = loss+20*penalty
    m = int(rank.argmin())
    return {'alignment':(102,120)[a],'operator':op,'signs':s,'orientation':o,
            'unit':cloud[m].tolist(),'best_loss':float(loss[m]),'rank':float(rank[m]),
            'coarse_feasible':int(np.sum((loss<=1)&(penalty==0)))}


data = []
refined = []
for a,op in product(range(2),ops):
    rows = [screen(a,op,s,o) for s,o in product(product((1,-1),repeat=2),(1,-1))]
    data.extend(rows)
    best = min(rows,key=lambda x:x['rank'])
    refined.append(K['solve'](kin,best,best['unit']))
print(json.dumps({'target':kin,'reactor_sin2':arch['reactor_sin2'],'catalogue':ops,
                  'cloud_per_component':len(cloud),'components':len(data),
                  'coarse':data,'refined':refined},indent=2))
