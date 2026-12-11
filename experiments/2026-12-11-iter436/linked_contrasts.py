import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[1]
box=[(".2954",".3222"),(".438",".502"),(".02134",".02362"),(".029",".0308"),
      (".002454",".002576"),("2.99","3.01")]
out=[]
for name in ("e_mu","e_tau"):
    with contextlib.redirect_stdout(StringIO()):
        p=runpy.run_path(str(root/"2026-12-11-iter425/rank_two_bound.py"),
            init_globals=dict(mean_square=True,tau_channel=name=="e_tau",
                              parameter_box=box,solar_link=(".0000738",".0000762")))
    out.append(dict(channel=name,**p["output"]))
print(json.dumps(out,indent=2))
