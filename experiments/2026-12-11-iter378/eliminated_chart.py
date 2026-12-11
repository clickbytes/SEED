"""Eliminate separate r_d and Q dimensions from the charged Gram inverse."""
from pathlib import Path

base = Path(__file__).resolve().parents[1] / '2026-12-11-iter370/operator_intervals.py'
s = base.read_text()
s = s.replace('def expressions(boxes,op,P,target=None):\n    y,z,Q,rd = [(boxes[:,0,i],boxes[:,1,i]) for i in range(4)]',
              '''def expressions(boxes,op,P,target=None,exact_rd=None):
    y,z,t = [(boxes[:,0,i],boxes[:,1,i]) for i in range(3)]
    if exact_rd is None:
        candidate = mul((B['low'][2]-1e-12,B['high'][2]+1e-12),t)
        rd = (np.maximum(B['low'][3]-1e-12,candidate[0]),np.minimum(B['high'][3]+1e-12,candidate[1]))
        assert np.all(rd[0]<=rd[1])
    else:
        rd = point(exact_rd,1e-12)''')
s = s.replace('    t = div(rd,Q)\n','')
s = s.replace("    lo,hi = outward(B['low']-1e-12,B['high']+1e-12)\n    boxes = np.array([[lo,hi]])", '''    l,h = outward(B['low']-1e-12,B['high']+1e-12)
    tlo,thi = div((l[3],h[3]),(l[2],h[2]))
    boxes = np.array([[np.r_[l[:2],tlo],np.r_[h[:2],thi]]])''')
s = s.replace('        i = [0,1,1,0,2,3][level%6]', '        i = [0,1,0,1,2][level%5]')
s = s.replace("value = np.r_[q['physical'][:2],actual['charged_ratio'],actual['down_mass_ratio']]", "value = np.r_[q['physical'][:2],actual['down_mass_ratio']/actual['charged_ratio']]")
s = s.replace("expressions(np.array([[value,value]]),q['operator'],P,actual['ckm_modulus_us'])",
              "expressions(np.array([[value,value]]),q['operator'],P,actual['ckm_modulus_us'],actual['down_mass_ratio'])")
s = s.replace("product(range(2),A['catalogue'],(1,-1))", "product(range(2),[(4.5,3,2/3),(3,4.5,1/6)],(1,-1))")
exec(compile(s,str(base),'exec'),{'__file__':str(base)})
