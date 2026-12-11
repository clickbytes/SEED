"""Upper phase band with original reactor support and both scalar cuts."""
import json
from pathlib import Path
import runpy

import numpy as np

HERE = Path(__file__).resolve().parent
OLD = runpy.run_path(str(HERE.parent/'2026-12-11-iter381'/'phase_gap.py'))
sample,certificate,dec = (OLD[k] for k in ('sample','certificate','dec'))


class Grid:
    def __init__(self,interior=False):
        self.interior = interior

    def __getattr__(self,key):
        return getattr(np,key)

    def linspace(self,lo,hi,n):
        if (lo,hi)==(255.1,256.25):
            return np.linspace(259.75,260.15,5) if self.interior else np.linspace(257.5,260.2,15)
        if self.interior and (lo,hi)==(.02135,.0222):
            return np.linspace(.02140,.02175,4)
        return np.linspace(lo,hi,n)


if __name__=='__main__':
    sample.__globals__['np'] = Grid()
    screen = sample()
    output = {'phase':[257.5,260.2],'screen':screen,'certificates':[]}
    if screen['best'] is not None and screen['best']['dms_margin']>0:
        sample.__globals__['np'] = Grid(interior=True)
        output['interior_confirmation'] = sample()
    dest = HERE/'output-upper-phase.json'
    dest.write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    if screen['best'] is None or screen['best']['dms_margin']<=0:
        for lo,hi in zip(('257.5','258.4','259.3'),('258.4','259.3','260.2')):
            folder = HERE/f'subband-{lo}-{hi}'
            folder.mkdir(exist_ok=True)
            certificate.__globals__.update(PHASE=(dec(lo).lo,dec(hi).hi),HERE=folder)
            output['certificates'].append(dict(phase=[lo,hi],**certificate()))
            dest.write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
    print(dest)
