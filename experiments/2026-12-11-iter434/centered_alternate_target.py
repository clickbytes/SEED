"""Apply the 403 restartable centered cover to the exact 325 target."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
previous = ROOT/'2026-12-11-iter403/restart_centered_cover.py'
s = previous.read_text()
s = s.replace("exec(compile(env['s'].rsplit('\\nres = []',1)[0],str(base),'exec'),kit)", '''target_code = env['s'].rsplit('\\nres = []',1)[0]
target_code = target_code.replace("(ROOT/'2026-12-11-iter317/output-splittings.txt').read_text(encoding='utf-8-sig'))[1]",
                                  "(ROOT/'2026-12-11-iter325/output-extended.txt').read_text(encoding='utf-8-sig'))[0]")
exec(compile(target_code,str(base),'exec'),kit)
assert kit['old']['target']['delta_deg']==256.25
assert len(kit['checks'])==6''')
a = s.index('            if depth==14:')
b = s.index('            order = ',a)
s = s[:a]+s[b:]
s = s.replace('ops = [(4.5,3,2/3),(3,1/6,6)]','ops = [(4.5,2,1),(4.5,3,2/3),(3,4.5,1/6)]')
s = s.replace("{'axes':['y','z','t']", "{'target':kit['old']['target'],'controls':kit['checks'],'axes':['y','z','t']")
exec(compile(s,str(previous),'exec'),{'__file__':str(previous)})
