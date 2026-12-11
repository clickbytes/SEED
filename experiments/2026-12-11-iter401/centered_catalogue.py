"""Apply the validated centered enclosure to the 15 unresolved classes."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
base = ROOT/'2026-12-11-iter370/operator_intervals.py'
previous = ROOT/'2026-12-11-iter396/centered_ratio.py'
env = {'__file__':str(previous)}
exec(compile(previous.read_text().rsplit('\nexec(compile',1)[0],str(previous),'exec'),env)
s = env['s'].replace('product((0,),[(4.5,3,2/3),(3,4.5,1/6)],(1,))','product(range(2),remain,(1,-1))')
exec(compile(s,str(base),'exec'),{'__file__':str(base)})
