"""Isolated replay of the negative-sign continuous cover in the phase gap."""
import gzip
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
OLD = runpy.run_path(str(HERE.parent/'2026-12-11-iter376'/'wide_signs.py'))
certify,dec = (OLD[k] for k in ('certify','dec'))
PHASE = dec('255.1').lo,dec('256.25').hi
certify.__globals__['PHASE'] = PHASE

if __name__=='__main__':
    out = {'phase_interval_decimal_degrees':['255.1','256.25'],'tests':[]}
    for pair in ((-1,-1),(-1,1)):
        summary,queue = certify(pair)
        out['tests'].append(summary)
        if queue:
            with gzip.open(HERE/f'remaining-{pair[0]}-{pair[1]}.json.gz','wt',encoding='utf-8') as f:
                json.dump(queue,f,separators=(',',':'))
    dest = HERE/'output-gap-negative-signs.json'
    dest.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(dest)
