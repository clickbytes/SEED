"""Count every speculative child while choosing splits by certified rejection."""
from itertools import product
from pathlib import Path
import json

import numpy as np

root = Path(__file__).resolve().parents[1]
prior = root/'2026-12-11-iter387/adaptive_cover.py'
env = {'__file__':str(prior)}
exec(compile(prior.read_text().split('\ndef adaptive',1)[0],str(prior),'exec'),env)
kit = env['kit']


def reject(boxes,op,P,o):
    h,d,ckm,td,jl,rej = kit['expressions'](boxes,op,P,orientation=o,contract=True)
    bad_v = [(f[0]>0)|(f[1]<0) for f in ckm]
    bad_td = [(f[0]>0)|(f[1]<0) for f in td]
    bad_j = [f[1]<=0 for f in jl]
    all_signs = np.logical_and.reduce([u|r|j for u,r,j in zip(bad_v,bad_td,bad_j)])
    return (h[0]>0)|(d[0]>0)|(d[1]<0)|rej|all_signs


def lookahead(op,P,o,budget):
    l,h = kit['outward'](kit['B']['low']-1e-12,kit['B']['high']+1e-12)
    tlo,thi = kit['div']((l[3],h[3]),(l[2],h[2]))
    boxes = np.array([[np.r_[l[:2],tlo],np.r_[h[:2],thi]]])
    widths = boxes[0,1]-boxes[0,0]
    def volume(items):
        return float(np.prod((items[:,1]-items[:,0])/widths,axis=1).sum())
    boxes = boxes[~reject(boxes,op,P,o)]
    nodes, parked, depth, speculative, split = 1, 0, 0, 0, 0
    parked_volume = 0.
    while len(boxes) and nodes+2<=budget:
        quota = (budget-nodes)//2
        preferred = [0,1,0,1,2][depth%5]
        dirs = [preferred]+[j for j in range(3) if j!=preferred]
        full = min(len(boxes),quota//3)
        partial = min(quota-3*full,3) if full<len(boxes) else 0
        parked += len(boxes)-full-int(partial>0)
        parked_volume += volume(boxes[full+int(partial>0):])
        next_level = []
        for batch, n in [(boxes[:full],3),(boxes[full:full+1],partial)]:
            if not n or not len(batch):
                continue
            child = np.repeat(batch[:,None,None,:,:],2*n,axis=1).reshape(len(batch),n,2,2,3)
            for idx,j in enumerate(dirs[:n]):
                mid = (batch[:,0,j]+batch[:,1,j])/2
                child[:,idx,0,1,j] = mid
                child[:,idx,1,0,j] = mid
            tested = reject(child.reshape(-1,2,3),op,P,o).reshape(len(batch),n,2)
            nodes += 2*n*len(batch)
            speculative += 2*(n-1)*len(batch)
            split += len(batch)
            choice = tested.sum(axis=2).argmax(axis=1)
            idx = np.arange(len(batch))
            next_level.append(child[idx,choice][~tested[idx,choice]])
        boxes = np.concatenate(next_level) if next_level else np.zeros((0,2,3))
        depth += 1
    assert nodes<=budget and nodes==1+2*split+speculative
    return dict(unresolved=parked+len(boxes),budget=budget,nodes=nodes,parked=parked,
                speculative=speculative,selected_splits=split,last_depth=depth,
                remaining_cover_fraction=parked_volume+volume(boxes))


op = (4.5,3,2/3)
rows = []
for a,o in product(range(2),(1,-1)):
    P,_ = kit['K']['desired'](kit['old']['target'],a,o)
    fixed = kit['bound'](op,P,True,o,True)
    fixed['remaining_cover_fraction'] = fixed['unresolved']*2**(-fixed['last_depth'])
    rows.append(dict(alignment=(102,120)[a],orientation=o,fixed=fixed,
                     lookahead=lookahead(op,P,o,fixed['nodes'])))
print(json.dumps({'operator':op,'comparisons':rows},indent=2))
