"""Extend exact 403 restart to all six untreated unresolved alternatives."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
previous = ROOT/'2026-12-11-iter403/restart_centered_cover.py'
s = previous.read_text()
s = s.replace('ops = [(4.5,3,2/3),(3,1/6,6)]','''open_401 = {tuple(q['operator']) for q in arch['results'] if q['centered']['unresolved']}
ops = sorted(open_401-{(4.5,3,2/3),(3,1/6,6),(3,4.5,1/6)})
assert len(ops)==6''')
exec(compile(s,str(previous),'exec'),{'__file__':str(previous)})
