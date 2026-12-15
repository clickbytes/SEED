import sys; sys.path.insert(0,'experiments')
import numpy as np
from scipy.optimize import fsolve, minimize_scalar
import R08F_foundation_higgs_criticality as R1, R08F2_foundation_3loop as F
_i=R1.init
def pts(lk,a3,g):
    R1.init=lambda Mt,Mh,**kw:_i(Mt,Mh,a3=a3)
    try:
        r,info,ier,msg=fsolve(lambda p:[F.at(p[0],p[1],10**lk,3)[0][6],F.at(p[0],p[1],10**lk,3)[1]],g,full_output=True,xtol=1e-10); return r
    finally: R1.init=_i
# Review recomputation (FIXLIST item 11): tangency chi2 at fixed alpha_s=0.1180, Mt 172.57 +- hypot(.29,.3), Mh 125.15 +- .24 (old inputs). Superseded by K22c_sourced_inputs.py.
for a3 in (0.1180,):
    g=[171.1,125.2]
    def f(lk,mt=172.57,st=np.hypot(.29,.3)):
        r=pts(lk,a3,g); g[:]=r; return ((r[0]-mt)/st)**2+((r[1]-125.15)/.24)**2
    m=minimize_scalar(f,bounds=(17.3,17.9),method='bounded',options=dict(xatol=1e-3)); print('a3',a3,'chi2',round(m.fun,2),'log10k',round(m.x,3))
