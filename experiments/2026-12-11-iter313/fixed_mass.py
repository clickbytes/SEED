import contextlib
from io import StringIO
import json
from pathlib import Path
import runpy

from scipy.optimize import brentq

root = Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    p = runpy.run_path(str(root / "2026-12-11-iter271/atmospheric_scan.py"))
c = runpy.run_path(str(root / "2026-12-11-iter289/charged_curve.py"))
prior = c["read"](305, "output-reactor.txt")
warm = next(row for row in prior if row["reactor_sin2"] == .02157)["crossings"][0]["trials"]
starts = [(s,w["unit"]) for s,w in zip(c["starts120"]+c["starts102"],warm,strict=True) if w["verified"]]
rows = []
def set_reactor(reactor):
    p["difference"].__globals__["reactor"] = reactor
    p["mass"].__globals__["reactor"] = reactor
    c["solve"].__globals__["reactor"] = reactor


def set_phase(phase):
    p["evaluate"].__globals__["delta"] = phase


def at_ratio(r):
    atm = brentq(lambda a:p["difference"](r,a), .438,.455, xtol=1e-14)
    m,n = p["evaluate"](r,atm)
    assert abs(m-n) < 1e-10
    return m,atm,p["solar_angle"](p["evaluate"].__globals__["delta"])


def verify(reactor,r,atmospheric_override=None,scale=.002514):
    set_reactor(reactor)
    if atmospheric_override is None:
        m,atm,sol = at_ratio(r)
    else:
        atm = atmospheric_override
        m,n = p["evaluate"](r,atm)
        assert abs(m-n) < 1e-10
        sol = p["solar_angle"](p["evaluate"].__globals__["delta"])
    assert abs(m*(scale/.002514)**.5-3) < 1e-10
    c["solve"].__globals__["atm"] = atm
    phase = p["evaluate"].__globals__["delta"]
    kin = dict(r=r, delta_deg=phase, solar_sin2=sol, atmospheric_eV2=scale,solar_eV2=r*scale)
    trials = [c["solve"](kin,s,w) for s,w in starts]
    best = {a:min((q for q in trials if q["alignment"]==a),key=lambda q:(not q["verified"],q["loss"]))
            for a in (102,120)}
    coords = dict(T12=sol,T13=reactor,T23=atm,DCP=phase,DMA=1000*scale)
    marginal = {key:all(t["intervals_3sigma"][k][0] <= val <= t["intervals_3sigma"][k][1]
                         for k,val in coords.items()) for key,t in p["tab"].items()}
    return dict(reactor_sin2=reactor,atmospheric_sin2=atm,target=kin,trials=trials,best=best,
                     pair=all(q["verified"] for q in best.values()),marginal_3sigma=marginal,
                     juno_1error=.0000738 <= r*scale <= .0000762)


if __name__ == "__main__":
    for reactor in (.02135,.02157,.02180,.02200):
        set_reactor(reactor)
        r = brentq(lambda r:at_ratio(r)[0]-3, .029,.0308,xtol=1e-14)
        rows.append(verify(reactor,r))
    print(json.dumps(rows,indent=2))
