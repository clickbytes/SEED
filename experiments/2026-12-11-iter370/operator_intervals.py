"""Outward interval filter using a closed 2x2 charged-factor inverse."""
from collections import Counter
from itertools import product
from pathlib import Path
import json
import runpy

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
A = json.loads((ROOT/'2026-12-11-iter366/output-operator-coverage.txt').read_text(encoding='utf-8-sig'))
old = json.loads((ROOT/'2026-12-11-iter317/output-splittings.txt').read_text(encoding='utf-8-sig'))[1]
K = runpy.run_path(str(ROOT/'2026-12-11-iter289/charged_curve.py'))
K['solve'].__globals__.update(atm=old['atmospheric_sin2'],reactor=old['reactor_sin2'])
B = K['B']
ckm_coeffs = []
for signs in product((1,-1),repeat=2):
    up = K['INV']['up_rotation'](signs).conj().T
    a,b = up[0,0].imag,up[0,1].real
    ckm_coeffs.append((b*b,a*a-b*b,-2*a*b))


def outward(a,b):
    return np.nextafter(a,-np.inf),np.nextafter(b,np.inf)


def point(a,pad=0):
    return outward(a-pad,a+pad)


def add(a,b):
    return outward(a[0]+b[0],a[1]+b[1])


def sub(a,b):
    return outward(a[0]-b[1],a[1]-b[0])


def mul(a,b):
    x = np.stack((a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]))
    return outward(x.min(axis=0),x.max(axis=0))


def div(a,b):
    assert np.all(b[0]>0)
    return mul(a,outward(1/b[1],1/b[0]))


def sq(a):
    return outward(np.where((a[0]<=0)&(a[1]>=0),0,np.minimum(a[0]**2,a[1]**2)),
                   np.maximum(a[0]**2,a[1]**2))


def expressions(boxes,op,P,target=None):
    y,z,Q,rd = [(boxes[:,0,i],boxes[:,1,i]) for i in range(4)]
    x,cy,cz = [point(v) for v in op]
    Y,Z = mul(cy,y),mul(cz,z)
    t = div(rd,Q)
    d = sub(point(1),sq(t))
    px,py,pr,pi = map(lambda q:point(q,1e-12),[P[0,0].real,P[1,1].real,P[0,1].real,P[0,1].imag])
    w11 = add(sub(point(1),mul(d,px)),mul(t,add(div(Z,Y),div(sq(x),mul(Y,Z)))))
    w22 = add(sub(point(1),mul(d,py)),mul(t,div(Y,Z)))
    wr = sub(sub(point(0),mul(d,pr)),mul(t,div(x,Z)))
    wi = sub(point(0),mul(d,pi))
    om = add(sq(wr),sq(wi))
    trw = add(w11,w22)
    # Heavy cap: w1/w2 <= sqrt(5), with the larger eigenvalue in the numerator.
    h = sub(add(sq(sub(w11,w22)),mul(point(4),om)),
            mul(point(((np.sqrt(5)-1)/(np.sqrt(5)+1))**2,1e-15),sq(trw)))
    # Use det W = t tr(H0^-1 H)*sqrt(det H0) + 2t², avoiding cancellation
    # by obtaining tr(H0^-1 H) from the sum of three explicit contributions.
    yinv = add(div(Z,Y),div(sq(x),mul(Y,Z)))
    zinv = div(Y,Z)
    cross = mul(point(2),mul(div(x,Z),mul(d,pr)))
    tw = add(add(mul(yinv,sub(point(1),mul(d,py))),
                 mul(zinv,sub(point(1),mul(d,px)))),sub(point(0),cross))
    # Mixed determinant uses cofactors of H, so H12=-d*P12 yields minus above.
    detw = add(mul(point(2),sq(t)),mul(t,tw))
    trd = add(add(mul(sq(y),add(sq(w11),om)),mul(add(point(1),sq(z)),add(sq(w22),om))),
              mul(point(2),mul(y,mul(wr,trw))))
    ratio_identity = sub(trd,mul(add(rd,div(point(1),rd)),mul(mul(y,z),detw)))
    detd = mul(mul(y,z),detw)
    base = mul(sub(point(1),sq(rd)),detd)
    pnum = sub(mul(rd,mul(sq(z),add(sq(w22),om))),mul(sq(rd),detd))
    xnum = mul(rd,mul(mul(y,z),mul(wi,trw)))
    target2 = sq((B['C']['LOW'][0]-1e-12,B['C']['HIGH'][0]+1e-12) if target is None else point(target,1e-12))
    ckm = [add(add(mul(sub(point(c0,1e-12),target2),base),mul(point(c1,1e-12),pnum)),
               mul(point(c2,1e-12),xnum)) for c0,c1,c2 in ckm_coeffs]
    return h,ratio_identity,ckm


def bound(op,P):
    lo,hi = outward(B['low']-1e-12,B['high']+1e-12)
    boxes = np.array([[lo,hi]])
    counts = Counter()
    for level in range(15):
        h,d,ckm = expressions(boxes,op,P)
        fail_h = h[0]>0
        fail_d = (d[0]>0)|(d[1]<0)
        fail_v = np.logical_and.reduce([(f[0]>0)|(f[1]<0) for f in ckm])
        counts['heavy'] += int(sum(fail_h))
        counts['down_ratio'] += int(sum(fail_d&~fail_h))
        counts['Vus'] += int(sum(fail_v&~(fail_h|fail_d)))
        boxes = boxes[~(fail_h|fail_d|fail_v)]
        if not len(boxes) or level==14:
            break
        i = [0,1,1,0,2,3][level%6]
        mid = (boxes[:,0,i]+boxes[:,1,i])/2
        a = boxes.copy()
        a[:,1,i] = mid
        boxes[:,0,i] = mid
        boxes = np.concatenate((a,boxes))
    return {'unresolved':len(boxes),'exclusion_counts':dict(counts),'last_depth':level}


checks = []
for q in old['trials']:
    if not q['verified']:
        continue
    a = int(q['alignment']==120)
    P,_ = K['desired'](old['target'],a,q['orientation'])
    actual = K['audit']['forward_gate_and_determinant'](np.array(q['physical']),
             K['INV']['up_rotation'](q['signs']),a,q['operator'],q['signs'])
    value = np.r_[q['physical'][:2],actual['charged_ratio'],actual['down_mass_ratio']]
    h,d,v = expressions(np.array([[value,value]]),q['operator'],P,actual['ckm_modulus_us'])
    assert h[1][0]<0 and d[0][0]<=0<=d[1][0], (a,q['operator'],h,d)
    vv = v[list(product((1,-1),repeat=2)).index(tuple(q['signs']))]
    assert vv[0][0]<=0<=vv[1][0], vv
    checks.append([q['alignment'],q['orientation'],h[1][0],d[0][0],d[1][0]])

res = []
for a, op, orientation in product(range(2),A['catalogue'],(1,-1)):
    P,_ = K['desired'](old['target'],a,orientation)
    res.append(dict(alignment=(102,120)[a],operator=op,orientation=orientation,**bound(op,P)))
print(json.dumps({'controls':checks,'results':res},indent=2))
