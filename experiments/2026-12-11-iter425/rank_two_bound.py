import contextlib
from itertools import product
from io import StringIO
import json
from pathlib import Path
import runpy

import numpy as np

root=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(StringIO()):
    v=runpy.run_path(str(root/"2026-12-11-iter252/enclose.py"))
I,dec=(v[k] for k in ("I","dec"))
spec=[(".309",".324"),(".438",".455"),(".02134",".02362"),(".029",".0308"),
      (".002503",".002530"),("2.99","3.01")]
spec=globals().get("parameter_box",spec)
# |δ−270°|<16° and π<22/7. Hence cos(δ−270°)>1−(.28)^2/2>.96.
assert 16*(I(22)/7/180).hi < .28
assert (1-dec(".28").square()/2).lo > .96


def bound(s,a,e,r,scale,mee):
    m3=1000*scale.sqrt()
    m2=m3*r.sqrt()
    u2=s*(1-e)
    er=(mee.square()-(m2*u2).square()-(m3*e).square())/(2*m2*m3)
    # sin δ is negative with magnitude greater than 0.96 throughout the stated band.
    K=((1-s)*(1-a)*a/(s*e)).sqrt()
    imR=K*dec(".96")
    EI=(u2*e).square()-er.square()
    if EI.lo<=0:
        return 0.
    # The unitarity bounds on the magnitudes of mu2 and mu3 bound the sum
    # of the two eμ moduli, without using correlated estimates.
    mu3=(a*(1-e)).sqrt()
    mu2=(1-mu3.square()).sqrt()
    max_e_mu=m2*u2.sqrt()*mu2+m3*e.sqrt()*mu3
    if globals().get("mean_square",False):
        # cos δ = sin(δ-270°). For x in [-16°,-10.7°], |sin(x)|≤|x|,
        # and |sin(x)|≥|x|−|x|³/6. Use deliberately outward decimal limits.
        cr=I(dec("-.28").lo,dec("-.18").hi)
        edge=I(107)/10*dec("3.14159")/180
        assert (edge-edge*edge.square()/6).lo>.18
        cross=2*((1-s)*(1-a)*s*a*e).sqrt()*cr
        if globals().get("tau_channel",False):
            mu2sq=(1-s)*a+s*(1-a)*e+cross
            mu3sq=(1-a)*(1-e)
            real_ratio=-1-(K*cr-a)
            max_e_mu=m2*u2.sqrt()*(1-mu3sq).sqrt()+m3*e.sqrt()*mu3sq.sqrt()
        else:
            mu2sq=(1-s)*(1-a)+s*a*e-cross
            mu3sq=mu3.square()
            real_ratio=K*cr-a
        mean=m2.square()*u2*mu2sq+m3.square()*e*mu3sq+2*m2*m3*er*real_ratio
        if mean.hi>0:
            mean_upper=I(0,mean.hi).sqrt().hi
            max_e_mu=I(0,min(max_e_mu.hi,mean_upper))
            return (2*m2*m3*EI.sqrt()*imR/I(max_e_mu.hi)).lo
    return (2*m2*m3*EI.sqrt()*imR/max_e_mu).lo


tiles=[]
for lo,hi in spec:
    low,high=dec(lo).lo,dec(hi).hi
    pts=np.linspace(low,high,5)
    tiles.append([I(float(a),float(b)) for a,b in zip(pts[:-1],pts[1:])])
total=0
disjoint=0
worst=None
for box in product(*tiles):
    if "solar_link" in globals():
        solar=I(dec(solar_link[0]).lo,dec(solar_link[1]).hi)
        allowance=solar/box[3]
        lo=max(box[4].lo,allowance.lo)
        hi=min(box[4].hi,allowance.hi)
        if lo>hi:
            disjoint+=1
            continue
        box=box[:4]+(I(lo,hi),)+box[5:]
    g=bound(*box)
    total+=1
    if worst is None or g<worst["gap_lower_meV"]:
        worst=dict(gap_lower_meV=g,box=[[b.lo,b.hi] for b in box])
archive=json.loads((root/"2026-12-11-iter361/output-matrix.txt").read_text(encoding="utf-8-sig"))
checked=0
for row in archive["rows"]:
    k=row["target"]
    coords=[k["solar_sin2"], k["r"], k["atmospheric_eV2"],row["reactor_sin2"]]
    tests=[spec[i] for i in (0,3,4,2)]
    if not (254.9<=k["delta_deg"]<=259.3 and all(float(lo)<=x<=float(hi)
                for x,(lo,hi) in zip(coords,tests))):
        continue
    # 361 does not archive the atmospheric angle in this reduced output.
    # Compare as numerical consistency controls only, not membership checks.
    contrast=row["diff"]["etau"][0] if globals().get("tau_channel",False) else -row["diff"]["emu"][1]
    assert contrast >= worst["gap_lower_meV"]
    checked+=1
output=dict(tiles=total,inputs=spec,dirac_phase_deg=[254.9,259.3],worst=worst,archive_controls=checked)
if "solar_link" in globals():
    output.update(disjoint=disjoint,solar_link=solar_link)
print(json.dumps(output,indent=2))
