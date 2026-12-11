"""Equal cover-test budget, relative-width split allocation."""
from collections import Counter
from itertools import product
from pathlib import Path
import json

import numpy as np

root = Path(__file__).resolve().parents[1]
wrapper = root/'2026-12-11-iter385/contracted_orientation.py'
env = {'__file__':str(wrapper)}
exec(compile(wrapper.read_text().rsplit('\nexec(compile',1)[0],str(wrapper),'exec'),env)
base = env['base']
s = env['s'].split('\nchecks = []')[0]
s = s.replace('    counts = Counter()','    counts = Counter()\n    nodes = 0')
s = s.replace('        h,d,ckm,td,jl,rejected', '        nodes += len(boxes)\n        h,d,ckm,td,jl,rejected')
s = s.replace("'unresolved':len(boxes)", "'nodes':nodes,'unresolved':len(boxes)")
kit = {'__file__':str(base)}
exec(compile(s,str(base),'exec'),kit)


def adaptive(op,P,o,budget):
    l,h = kit['outward'](kit['B']['low']-1e-12,kit['B']['high']+1e-12)
    tlo,thi = kit['div']((l[3],h[3]),(l[2],h[2]))
    boxes = np.array([[np.r_[l[:2],tlo],np.r_[h[:2],thi]]])
    nodes, parked, level = 0, 0, 0
    counts = Counter()
    while len(boxes):
        nodes += len(boxes)
        h,d,ckm,td,jl,rej = kit['expressions'](boxes,op,P,orientation=o,contract=True)
        fail_h = h[0]>0
        fail_d = (d[0]>0)|(d[1]<0)
        bad_v = [(f[0]>0)|(f[1]<0) for f in ckm]
        bad_td = [(f[0]>0)|(f[1]<0) for f in td]
        bad_j = [f[1]<=0 for f in jl]
        fail_c = np.logical_and.reduce([v|r|j for v,r,j in zip(bad_v,bad_td,bad_j)])
        rejected = fail_h|fail_d|rej|fail_c
        for key,mask in [('heavy',fail_h),('down_ratio',fail_d&~fail_h),
                         ('contract',rej&~(fail_d|fail_h)),('CKM',fail_c&~(rej|fail_d|fail_h))]:
            counts[key] += int(sum(mask))
        boxes = boxes[~rejected]
        quota = (budget-nodes)//2
        if quota==0:
            break
        widths = (boxes[:,1]-boxes[:,0])/(boxes[:,1]+boxes[:,0])
        if len(boxes)>quota:
            ix = np.argsort(-widths.max(axis=1),kind='stable')[:quota]
            parked += len(boxes)-quota
            boxes,widths = boxes[ix],widths[ix]
        dims = widths.argmax(axis=1)
        j = np.arange(len(boxes))
        mid = (boxes[j,0,dims]+boxes[j,1,dims])/2
        a = boxes.copy()
        a[j,1,dims] = mid
        boxes[j,0,dims] = mid
        boxes = np.concatenate((a,boxes))
        level += 1
    assert nodes<=budget
    return {'unresolved':parked+len(boxes),'budget':budget,'nodes':nodes,'last_depth':level,
            'parked':parked,'exclusion_counts':dict(counts)}


op = (4.5,3,2/3)
data = []
for a,o in product(range(2),(1,-1)):
    P,_ = kit['K']['desired'](kit['old']['target'],a,o)
    baseline = kit['bound'](op,P,True,o,True)
    att = adaptive(op,P,o,baseline['nodes'])
    data.append({'alignment':(102,120)[a],'orientation':o,'baseline':baseline,'adaptive':att})
print(json.dumps({'operator':op,'comparisons':data},indent=2))
