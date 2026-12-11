"""Finite 366-comparable all-operator screen for the 120 onset target."""
from itertools import product
import json
from pathlib import Path
import runpy

import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
OLD=runpy.run_path(str(ROOT/'2026-12-11-iter335'/'equal_invariant_completion.py'))
K=OLD['LEGACY']
B,C,I,S,G=(K[k] for k in ('B','C','INV','SHARED','JOINT'))
solve=K['solve']
arch=OLD['read'](412,'output-charge-onset.json')['cases'][0]
kin=arch['target']
ops=[tuple(x) for x in runpy.run_path(str(ROOT/'2026-12-10-iter185'/'profiled_policy.py'))['representatives']()]
anchors=[q['unit'] for q in arch['trials'] if q['verified']]
cloud=np.r_[np.random.default_rng(366405).random((128,4)),np.array(anchors)]
solve.__globals__.update(atm=kin['atmospheric_sin2'],reactor=kin['reactor_sin2'],desired=OLD['same_positive_projector'])


def screen(op,s,o):
    P,alpha=OLD['same_positive_projector'](kin,1,o)
    left=I['up_rotation'](s)
    ph=B['recover'](cloud,op,P,alpha,kin['r'])
    score=S['evaluate'](ph,1,left,op)
    _,down,_,_=S['blocks'](ph,op)
    d=np.tile(np.eye(3,dtype=complex),(len(ph),1,1))
    d[:,:2,:2]=np.linalg.svd(down)[0][:,:,::-1]
    V=left.conj().T@d
    j=o*np.imag(V[:,0,0]*V[:,1,1]*V[:,0,1].conj()*V[:,1,0].conj())/.00003
    vals=np.c_[score[:,[7,15,8]],ph[:,0],score[:,9],ph[:,5],ph[:,6]]
    u=((vals-C['LOW'])/(C['HIGH']-C['LOW']))[:,:5]
    loss=np.maximum(G['joint'](score),ph[:,2]/2)
    penalty=np.maximum(0,-np.c_[u,1-u,j].min(axis=1))
    rank=loss+20*penalty
    m=int(rank.argmin())
    return {'alignment':120,'operator':op,'signs':s,'orientation':o,'unit':cloud[m].tolist(),
            'best_loss':float(loss[m]),'rank':float(rank[m]),'coarse_feasible':int(np.sum((loss<=1)&(penalty==0)))}


def refine(row):
    x=solve(kin,row,row['unit'])
    left=I['up_rotation'](x['signs'])
    fwd=K['audit']['forward_gate_and_determinant'](np.array(x['physical']),left,int(x['alignment']==120),x['operator'],x['signs'])
    x['gate_decomposition']={'shared':fwd['shared_gate'],'held_out_quark':fwd['held_out_quark_residuals'],
                             'half_heavy_mixing':x['heavy']/2}
    if x['verified']:
        x['independent_signed_CP']=OLD['CHECK']['compute'](x,kin['delta_deg'],kin['atmospheric_eV2'])
    return x


if __name__=='__main__':
    assert len(ops)==29 and len(set(ops))==29
    control=refine(arch['best']['102'])
    assert control['verified']
    all_rows=[]; first=[]; remaining=[]
    for op in ops:
        rows=sorted((screen(op,s,o) for s,o in product(product((1,-1),repeat=2),(1,-1))),key=lambda x:x['rank'])
        all_rows.extend(rows); first.append(rows[0]); remaining.extend(rows[1:])
    second=sorted(remaining,key=lambda x:x['rank'])[:12]
    fits1=[refine(row) for row in first]
    fits2=[refine(row) for row in second]
    dest=HERE/'output-catalogue-onset.json'
    out={'target':kin,'positive_control':control,'cloud_per_component':len(cloud),'components':len(all_rows),
         'coarse':all_rows,'tier1':fits1,'tier2':fits2,
         'best':min(fits1+fits2,key=lambda x:(not x['verified'],x['loss']))}
    dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(dest)
