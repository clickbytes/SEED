"""Run archived deterministic multistart with only the three CKM objectives."""
from pathlib import Path

source = Path(__file__).resolve().parents[1] / '2026-12-11-iter349/multistart.py'
script = source.read_text()
script = script.replace('d,m = evaluate(tuple(w[:8]))', 'd,m = evaluate(tuple(w[:8]))\n        d = d[2:]')
script = script.replace("'max_normalized':float(max(abs(d)))", "'max_normalized':float(max(abs(d[2:])))")
script = script.replace('maxiter\':180', 'maxiter\':220')
exec(compile(script, str(source), 'exec'), {'__file__':str(source)})
