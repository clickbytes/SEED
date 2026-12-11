"""Finite operator screen for a different verified archive target."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
previous = ROOT/'2026-12-11-iter366/operator_coverage.py'
s = previous.read_text().replace("(ROOT/'2026-12-11-iter317/output-splittings.txt').read_text(encoding='utf-8-sig'))[1]",
                                "(ROOT/'2026-12-11-iter325/output-extended.txt').read_text(encoding='utf-8-sig'))[0]\nassert arch['target']['delta_deg']==256.25 and arch['pair']")
exec(compile(s,str(previous),'exec'),{'__file__':str(previous)})
