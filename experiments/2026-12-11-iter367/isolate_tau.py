"""Contract the narrow same-direction remainder and bound its common mass."""
from collections import Counter, deque
import gzip
import json
import math
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PRIOR = runpy.run_path(str(ROOT / "2026-12-11-iter358" / "narrow_remainder.py"))
B, I, dec, trig = (PRIOR[k] for k in ("B","I","dec","trig"))
REFERENCE, RANGE = B["mass3"], B["MASS_REQUIRED"]
intersect = PRIOR["intersect"]


class Dual:
    def __init__(self,val,d=None):
        self.v = val if isinstance(val,I) else I(val)
        self.d = d if isinstance(d,I) else I(0 if d is None else d)

    @staticmethod
    def wrap(value):
        return value if isinstance(value,Dual) else Dual(value)

    def __add__(self, value):
        other = self.wrap(value)
        return Dual(self.v+other.v,self.d+other.d)

    __radd__ = __add__

    def __neg__(self):
        return Dual(-self.v,-self.d)

    def __sub__(self,value):
        return self+-self.wrap(value)

    def __rsub__(self,value):
        return self.wrap(value)+-self

    def __mul__(self,value):
        other = self.wrap(value)
        return Dual(self.v*other.v,self.d*other.v+self.v*other.d)

    __rmul__ = __mul__

    def __truediv__(self,value):
        other = self.wrap(value)
        return Dual(self.v/other.v,(self.d*other.v-self.v*other.d)/other.v.square())

    def __rtruediv__(self,value):
        return self.wrap(value)/self

    def sqrt(self):
        value = self.v.sqrt()
        return Dual(value,self.d/(2*value))

    def square(self):
        return Dual(self.v.square(),2*self.v*self.d)


def product(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c


def tau_arg(r,t,align):
    S = r*5/6+(1-r)*t
    c,k = 1+r-S,5*r/36
    l3 = 4/(c+(c.square()-8*k).sqrt()) if align == 0 else 2/S
    l2 = r*l3
    eps = l3*r.sqrt()/6
    x = ((1+r)*l3-4-25*eps.square())/8
    y = (eps.square()-x.square()).sqrt()
    if align == 0:
        gre = 4+20*x+40*eps.square()+16*(x.square()-y.square())+100*eps.square()*x
        gim = (12+32*x+100*eps.square())*y
        mre,mim = 1+4*x,4*y
        return product((l3*mre-gre,gim-l3*mim),(gre-l2*mre,gim-l2*mim))
    gre,gim = 4+4*x,-4*y
    return product((l3-gre,gim),(gre-l2,gim))


def contract(r,t):
    z1,z2 = B["spectral"](r,1-t,I(0),0), B["spectral"](r,1-t,I(0),1)
    if z1 is None or z2 is None:
        return None, "intrinsic"
    x,y = product(z1,(z2[0],-z2[1]))
    if x.hi < 0 or y.hi < 0 or y.lo > 0:
        return None, "direction"
    try:
        a = tau_arg(Dual(r),Dual(t,1),0)
        b = tau_arg(Dual(r),Dual(t,1),1)
        derivative = product(a,(b[0],-b[1]))[1].d
        if derivative.lo <= 0 <= derivative.hi:
            return t, "none"
        mid = (t.lo+t.hi)/2
        a = tau_arg(Dual(r),Dual(mid),0)
        b = tau_arg(Dual(r),Dual(mid),1)
        value = product(a,(b[0],-b[1]))[1].v
        new = intersect(t, I(mid)-value/derivative)
        return new, "newton" if new is not None else "newton_empty"
    except AssertionError:
        return t, "none"


def angles(t,e,phase):
    cs,sn = trig(*phase)
    a = 1-t/(1-e)
    B["mass"].__globals__.update(SOLAR=(.25,.4),CS=cs,SN=sn)
    B["solar_bounds"].cache_clear()
    s = B["solar_bounds"](a.lo,a.hi,e.lo,e.hi)
    assert s is not None
    return a,s,cs,sn


def mass(r,t,e,phase,derivative=None):
    a,s,cs,sn = angles(t,e,phase)
    l3 = 2/((I(5)/6)*r+(1-r)*t)
    norm_scalar = (1-r).square()*r.sqrt()*(I(5)/6-t).square()*t*l3.square()*l3
    z = B["spectral"](r,1-t,I(0),1)
    if z is None:
        return None
    if derivative:
        ee = Dual(e, int(derivative=="reactor"))
        aa = 1-Dual(t)/(1-ee)
        cc = Dual(cs,-sn if derivative=="phase" else 0)
        ss = Dual(sn,cs if derivative=="phase" else 0)
        ff = Dual(s)*aa+(1-Dual(s))*(1-aa)*ee-2*(Dual(s)*(1-Dual(s))*aa*(1-aa)*ee).sqrt()*cc
        b = (1-a)*e
        derivative_s = a-b-cs*(1-2*s)*(a*b).sqrt()/(s*(1-s)).sqrt()
        sol = Dual(s,-ff.d/derivative_s)
        norm = Dual(norm_scalar)
        mass_a = Dual(REFERENCE*r.sqrt())
        mass_b = Dual(REFERENCE)
        sector = tuple(Dual(v) for v in z)
    else:
        aa,ee,cc,ss,sol,norm = a,e,cs,sn,s,norm_scalar
        mass_a,mass_b,sector = REFERENCE*r.sqrt(),REFERENCE,z
    pref = sol.sqrt()*(1-aa).sqrt()*ee.sqrt()
    vt2 = (-(1-sol).sqrt()*aa.sqrt()-pref*cc,-pref*ss)
    electron = product((cc,ss),(vt2[0],-vt2[1]))
    phase_term = product(product(electron,electron),sector)[0]/norm
    A,Bb = mass_a*sol*(1-ee),mass_b*ee
    result = A.square()+Bb.square()+2*A*Bb*phase_term
    return result.d if derivative else I(max(0,result.lo),result.hi).sqrt()


def lower_mass(r,t,e,phase,counts):
    for mode in ("reactor","phase"):
        derivative = mass(r,t,e,phase,mode)
        if derivative is None:
            return None
        if derivative.lo > 0 or derivative.hi < 0:
            increasing = derivative.lo > 0
            counts[f"monotone_{mode}"] += 1
            if mode == "reactor":
                e = I(e.lo if increasing else e.hi)
            else:
                extremum = phase[0] if increasing else phase[1]
                phase = (extremum,extremum)
    return mass(r,t,e,phase)


def controls():
    cases = json.loads((ROOT / "2026-12-11-iter314" / "output-intrinsic-pairs.json").read_text(encoding="utf-8-sig"))
    n = 0
    for row in cases["reactor_groups"]:
        q = next(a for a in row["pairs"] if a["intrinsic_signs"] == [1,1])
        for hit in q["crossings"][::25]:
            r,e,atm = (dec(str(hit["r"])), dec(str(row["reactor_sin2"])), dec(str(hit["atmospheric_sin2"])))
            t = (1-atm)*(1-e)
            bound, why = contract(r,t)
            if bound is None and why == "direction":
                bound,_ = contract(r,I(t.lo-1e-11,t.hi+1e-11))
            found = mass(r,t,e,(255,255))
            assert bound and found.lo-1e-9 <= hit["original_mass_meV"] <= found.hi+1e-9
            n += 1
    return n


def cover(domain):
    todo = deque([(domain,0)])
    stats = Counter()
    min_rejected_mass = math.inf
    while todo and stats["visited"] < 180000:
        box,depth = todo.popleft()
        r,t,e = (I(*interval) for interval in box[:3])
        phase = box[3]
        stats["visited"] += 1
        shrunk,reason = contract(r,t)
        if shrunk is None:
            stats[reason] += 1
            continue
        if shrunk.hi-shrunk.lo < .99*(t.hi-t.lo):
            stats["root_contractions"] += 1
        bound = lower_mass(r,shrunk,e,phase,stats)
        if bound is None:
            stats["intrinsic"] += 1
            continue
        if bound.lo > RANGE.hi:
            stats["high_mass"] += 1
            min_rejected_mass = min(min_rejected_mass,bound.lo)
            continue
        # A lower bound cannot establish that the mass is too small.
        refined = [box[0],(shrunk.lo,shrunk.hi),box[2],box[3]]
        weights = (1/.00045,3/.00147,1/.000425,1/.2)
        axis = max(range(4),key=lambda j:(refined[j][1]-refined[j][0])*weights[j])
        lo,hi = refined[axis]
        mid = (lo+hi)/2
        todo.extend((tuple(refined[:axis]+[iv]+refined[axis+1:]),depth+1) for iv in ((lo,mid),(mid,hi)))
    return {"visited":stats["visited"],"counts":dict(stats),"certified":not todo,
            "minimum_pruned_mass_lower":min_rejected_mass if math.isfinite(min_rejected_mass) else None,
            "unresolved":len(todo),"unresolved_examples":list(todo)[:10]}, list(todo)


if __name__ == "__main__":
    checked = controls()
    source = ROOT / "2026-12-11-iter358" / "remaining-narrow-queue.json.gz"
    with gzip.open(source,"rt",encoding="utf-8") as file:
        rows = json.load(file)
    domain = tuple((min(row[0][j][0] for row in rows),max(row[0][j][1] for row in rows)) for j in range(4))
    result,queue = cover(domain)
    path = HERE / "output-isolation.json"
    path.write_text(json.dumps({"input_boxes":len(rows),"projected_domain":domain,"controls":checked,
                      "reference_mass_allowed":[RANGE.lo,RANGE.hi],**result},indent=2)+"\n", encoding="utf-8")
    if queue:
        with gzip.open(HERE/"remaining-queue.json.gz","wt",encoding="utf-8") as file:
            json.dump(queue,file,separators=(",",":"))
    print(path)
