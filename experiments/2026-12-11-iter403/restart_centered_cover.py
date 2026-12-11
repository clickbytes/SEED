"""Encode surviving dyadic box paths and restart them deterministically."""
from itertools import product
from pathlib import Path
import json

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
base = ROOT/'2026-12-11-iter370/operator_intervals.py'
previous = ROOT/'2026-12-11-iter396/centered_ratio.py'
env = {'__file__':str(previous)}
exec(compile(previous.read_text().rsplit('\nexec(compile',1)[0],str(previous),'exec'),env)
kit = {'__file__':str(base)}
exec(compile(env['s'].rsplit('\nres = []',1)[0],str(base),'exec'),kit)
arch = json.loads((ROOT/'2026-12-11-iter401/output-centered-catalogue.txt').read_text(encoding='utf-8-sig'))
lo,hi = kit['outward'](kit['B']['low']-1e-12,kit['B']['high']+1e-12)
tlo,thi = kit['div']((lo[3],hi[3]),(lo[2],hi[2]))
initial = np.array([np.r_[lo[:2],tlo],np.r_[hi[:2],thi]])
schedule = [0,1,0,1,2]


def expand(boxes,codes,depth):
    i = schedule[depth%5]
    mid = (boxes[:,0,i]+boxes[:,1,i])/2
    a,b = boxes.copy(),boxes.copy()
    a[:,1,i],b[:,0,i] = mid,mid
    return np.concatenate((a,b)), np.r_[2*codes,2*codes+1]


def decode(codes,depth):
    boxes = np.tile(initial,(len(codes),1,1))
    for level in range(depth):
        i = schedule[level%5]
        mid = (boxes[:,0,i]+boxes[:,1,i])/2
        high = ((codes>>(depth-1-level))&1).astype(bool)
        boxes[~high,1,i],boxes[high,0,i] = mid[~high],mid[high]
    return boxes


def reject(boxes,op,P,o):
    h,d,ckm,td,jl,rej = kit['expressions'](boxes,op,P,orientation=o,contract=True,centered=True)
    bad_v = [(f[0]>0)|(f[1]<0) for f in ckm]
    bad_td = [(f[0]>0)|(f[1]<0) for f in td]
    bad_j = [f[1]<=0 for f in jl]
    all_signs = np.logical_and.reduce([u|r|j for u,r,j in zip(bad_v,bad_td,bad_j)])
    return (h[0]>0)|(d[0]>0)|(d[1]<0)|rej|all_signs


def run(a,o,op):
    P,_ = kit['K']['desired'](kit['old']['target'],a,o)
    boxes = initial[None,:]
    codes = np.array([0],dtype=np.int64)
    levels, snapshots = [], {}
    for depth in range(18):
        n = len(codes)
        if n:
            gone = reject(boxes,op,P,o)
            boxes,codes = boxes[~gone],codes[~gone]
        levels.append({'depth':depth,'tested':n,'unresolved':len(codes)})
        if depth in (14,17):
            if depth==14:
                archived = next(q for q in arch['results'] if q['alignment']==(102,120)[a] and
                                q['orientation']==o and q['operator']==list(op))
                assert archived['centered']['unresolved']==len(codes)
            order = np.argsort(codes)
            codes,boxes = codes[order],boxes[order]
            restarted = decode(codes,depth)
            np.testing.assert_array_equal(restarted,boxes)
            boxes = restarted
            snapshots[str(depth)] = dict(codes=codes.tolist(),
                projections=[boxes[:,0].min(axis=0).tolist(),boxes[:,1].max(axis=0).tolist()] if len(codes) else [])
        if depth<17:
            boxes,codes = expand(boxes,codes,depth)
    return dict(alignment=(102,120)[a],orientation=o,operator=op,levels=levels,covers=snapshots)


ops = [(4.5,3,2/3),(3,1/6,6)]
results = [run(a,o,op) for op,a,o in product(ops,range(2),(1,-1))]
print(json.dumps({'axes':['y','z','t'],'root':initial.tolist(),'schedule':schedule,
                  'encoding':'read depth bits highest first, 0 lower and 1 upper',
                  'results':results},indent=2))
