"""Mean-value enclosure to tighten cancellation-heavy down trace/determinant."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
base = ROOT/'2026-12-11-iter370/operator_intervals.py'
previous = ROOT/'2026-12-11-iter385/contracted_orientation.py'
ctx = {'__file__':str(previous)}
exec(compile(previous.read_text().rsplit('\nexec(compile',1)[0],str(previous),'exec'),ctx)
s = ctx['s']
helpers = '''
class Dual:
    def __init__(self,val,d=None):
        self.v = val
        self.d = d if d is not None else (point(0),)*3

    def __add__(a,b):
        return Dual(add(a.v,b.v),tuple(add(x,y) for x,y in zip(a.d,b.d)))

    def __sub__(a,b):
        return Dual(sub(a.v,b.v),tuple(sub(x,y) for x,y in zip(a.d,b.d)))

    def __mul__(a,b):
        return Dual(mul(a.v,b.v),tuple(add(mul(a.v,y),mul(x,b.v)) for x,y in zip(a.d,b.d)))

    def __truediv__(a,b):
        q = div(a.v,b.v)
        return Dual(q,tuple(div(sub(x,mul(q,y)),b.v) for x,y in zip(a.d,b.d)))

    def squared(a):
        return Dual(sq(a.v),tuple(mul(point(2),mul(a.v,d)) for d in a.d))


def trace_ratio(boxes,op,P):
    y,z,t = [Dual((boxes[:,0,i],boxes[:,1,i]),tuple(point(float(i==j)) for j in range(3))) for i in range(3)]
    x,cy,cz = [Dual(point(v)) for v in op]
    c0,c1,c2 = [Dual(point(v)) for v in range(3)]
    Y,Z = cy*y,cz*z
    d = c1-t.squared()
    px,py,pr,pi = map(lambda q:Dual(point(q,1e-12)),[P[0,0].real,P[1,1].real,P[0,1].real,P[0,1].imag])
    yinv = Z/Y+x.squared()/(Y*Z)
    zinv = Y/Z
    w11,w22 = c1-d*px+t*yinv,c1-d*py+t*zinv
    wr,wi = c0-d*pr-t*x/Z,c0-d*pi
    om = wr.squared()+wi.squared()
    tw = yinv*(c1-d*py)+zinv*(c1-d*px)-c2*(x/Z)*d*pr
    detw = c2*t.squared()+t*tw
    trd = y.squared()*(w11.squared()+om)+(c1+z.squared())*(w22.squared()+om)+c2*y*wr*(w11+w22)
    detd = y*z*detw
    good = detd.v[0]>0
    detd = Dual(tuple(np.where(good,b,1.) for b in detd.v),detd.d)
    return good,trd/detd


def centered_ratio(boxes,op,P):
    good,T = trace_ratio(boxes,op,P)
    mid = (boxes[:,0]+boxes[:,1])/2
    good_mid,center = trace_ratio(np.stack((mid,mid),axis=1),op,P)
    out = center.v
    for k in range(3):
        offset = sub((boxes[:,0,k],boxes[:,1,k]),(mid[:,k],mid[:,k]))
        out = add(out,mul(offset,T.d[k]))
    return good&good_mid,out

'''
s = s.replace('def expressions(',helpers+'\ndef expressions(')
s = s.replace('orientation=0,contract=False','orientation=0,contract=False,centered=False')
s = s.replace('        T = div(trd,safe)\n', '''        T = div(trd,safe)
        if centered:
            ok,C0 = centered_ratio(boxes,op,P)
            both = good&ok
            old = T
            T = tuple(np.where(both,b,a) for a,b in zip(T,(np.maximum(T[0],C0[0]),np.minimum(T[1],C0[1]))))
            assert np.all(T[0]<=T[1])
            stat['covered'] += int(sum(both))
            stat['strictly_tightened'] += int(sum(both&((T[1]-T[0])<(old[1]-old[0]))))
            stat['max_contraction'] = max(stat['max_contraction'],float(max((old[1]-old[0])-(T[1]-T[0]),default=0)))
''')
s = s.replace('def bound(op,P,two_rows,orientation,contract):','def bound(op,P,two_rows,orientation,contract,centered=False):')
s = s.replace('    counts = Counter()','    counts = Counter()\n    stat.clear()\n    nodes = 0')
s = s.replace('        h,d,ckm,td,jl,rejected = expressions','        nodes += len(boxes)\n        h,d,ckm,td,jl,rejected = expressions')
s = s.replace('orientation=orientation,contract=contract)', 'orientation=orientation,contract=contract,centered=centered)')
s = s.replace("'unresolved':len(boxes)","'nodes':nodes,'mean_value':dict(stat),'unresolved':len(boxes)")
s = s.replace('checks = []','stat = Counter()\nchecks = []')
s = s.replace("q['orientation'],True)","q['orientation'],True,True)")
s = s.replace('product(range(2),remain,(1,-1))','product((0,),[(4.5,3,2/3),(3,4.5,1/6)],(1,))')
s = s.replace('baseline=bound(op,P,True,orientation,False),contracted=bound(op,P,True,orientation,True)',
              'baseline=bound(op,P,True,orientation,True),centered=bound(op,P,True,orientation,True,True)')
exec(compile(s,str(base),'exec'),{'__file__':str(base)})
