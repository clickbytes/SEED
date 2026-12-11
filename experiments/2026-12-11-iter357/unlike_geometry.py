"""Check discrete CKM sectors before applying the charged-projector fits."""
from itertools import product
from pathlib import Path
import json
import runpy

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
A = runpy.run_path(str(ROOT/'2026-12-11-iter204/independent_audit.py'))
I, op = A['INV'], (3,4.5,1/6)
S,G = I['SHARED'],I['CHECK']
archive = json.loads((ROOT/'2026-12-11-iter317/output-splittings.txt').read_text(encoding='utf-8-sig'))[1]
rows = [[t for t in archive['trials'] if t['verified'] and t['alignment']==a] for a in (102,120)]
pairs = [p for p in product(*rows) if p[0]['signs']!=p[1]['signs']]
points = np.stack(np.meshgrid(*(np.linspace(I['LOW'][k],I['HIGH'][k],81) for k in (0,1))),-1).reshape(-1,2)
tests = np.c_[points,np.broadcast_to([.05,.185,.185,archive['target']['r'],4],(len(points),5))]


def build(s):
    left = I['up_rotation'](s)
    p,_,raw_ok = I['reconstruct'](tests,left,1)
    d = S['blocks'](p,op)[1]
    ud = np.broadcast_to(np.eye(3,dtype=complex),(len(d),3,3)).copy()
    ud[:,:2,:2] = np.linalg.svd(d)[0][:,:,::-1]
    v = left.conj().T@ud
    j = np.imag(v[:,0,0]*v[:,1,1]*v[:,0,1].conj()*v[:,1,0].conj())
    alpha = abs(np.degrees(np.angle(-v[:,2,0]*v[:,2,2].conj()/(v[:,0,0]*v[:,0,2].conj()))))
    gam = abs(np.degrees(np.angle(-v[:,0,0]*v[:,0,2].conj()/(v[:,1,0]*v[:,1,2].conj()))))
    return abs(v),j,np.c_[alpha,gam,points[:,1]],raw_ok,abs(left.conj().T[:,2])


cache = {tuple(t['signs']):build(t['signs']) for t in rows[0]+rows[1]}
out = []
for a,b in pairs:
    ma,ja,ha,va,col_a = cache[tuple(a['signs'])]
    mb,jb,hb,vb,col_b = cache[tuple(b['signs'])]
    ok = va&vb&(ja*a['orientation']>0)&(jb*b['orientation']>0)
    held = ok&(G['residual'](ha).max(axis=1)<=1)&(G['residual'](hb).max(axis=1)<=1)
    assert np.any(held)
    out.append(dict(signs=[a['signs'],b['signs']],orientation=[a['orientation'],b['orientation']],
                    third_columns=[col_a.tolist(),col_b.tolist()],compatible_grid=int(sum(ok)),
                    both_held_compatible=int(sum(held)),max_moduli_residual=float(abs(ma[held]-mb[held]).max()),
                    max_abs_J_residual=float(abs(abs(ja[held])-abs(jb[held])).max()),
                    min_signed_J_residual=float(abs(ja[held]-jb[held]).min()),
                    max_alpha_gamma_residual=float(abs(ha[held,:2]-hb[held,:2]).max()),
                    shared_grid_extrema=[points[held].min(axis=0).tolist(),points[held].max(axis=0).tolist()],
                    abs_J_range=[float(abs(ja[held]).min()),float(abs(ja[held]).max())]))
print(json.dumps({'grid':81,'pairs':out},indent=2))
