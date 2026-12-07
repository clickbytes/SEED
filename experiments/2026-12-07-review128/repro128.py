"""Review of iteration 128: rerun experiment scripts and compare their standard output with the stored output file.

Run: python repro128.py results.json   (resumes from an existing results file; the first 16 entries of the stored run
came from an untargeted pass in folder order with a 75 s limit, the rest from the KEY list with a 240 s limit).
"""
import subprocess, sys, json, re, time, difflib
from pathlib import Path
R = Path(__file__).resolve().parents[2]; PY = sys.executable  # Windows only: a timed-out child is stopped with taskkill
out = Path(sys.argv[1]); res = json.loads(out.read_text()) if out.exists() else []
done = {r["script"] for r in res}
def norm(s): return [l.rstrip() for l in s.replace("\r\n", "\n").strip().split("\n")]
KEY = ["iter47", "iter54", "iter55", "iter61", "iter99", "iter101", "iter105", "iter106", "iter112", "iter113", "iter114", "iter115", "erratum115", "iter116", "iter117", "iter118", "iter119", "analysis120", "iter122", "iter123", "iter124", "iter125", "iter127", "synthesis"]
for d in sorted((R / "experiments").iterdir()):
    if not d.is_dir() or not any(d.name.endswith("-" + k) for k in KEY): continue
    pys = sorted(d.glob("*.py")); outs = sorted(d.glob("output*.txt"))
    pairs = []
    if len(pys) == 1 and len(outs) == 1: pairs = [(pys[0], outs[0])]
    else:
        for p in pys:
            for o in outs:
                st = o.stem.replace("output-", "").replace("output_", "")
                if st == p.stem: pairs.append((p, o))
    for p, o in pairs:
        if str(p.relative_to(R)) in done: continue
        src = p.read_text(encoding="utf-8", errors="replace")
        if re.search(r"urllib|requests|urlopen|torch|cupy|numba", src):
            res.append(dict(script=str(p.relative_to(R)), status="skipped (network or GPU)")); continue
        rec = dict(script=str(p.relative_to(R)))
        t0 = time.time(); got = None
        for cwd in (R, d):
            pr = subprocess.Popen([PY, "-I", str(p)], cwd=str(cwd), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
            try:
                so, se = pr.communicate(timeout=240)
            except subprocess.TimeoutExpired:
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(pr.pid)], capture_output=True)
                try: pr.communicate(timeout=10)
                except Exception: pass
                rec["status"] = "timeout"; break
            class r: returncode = pr.returncode; stdout = so; stderr = se
            if r.returncode == 0: got = r.stdout; break
            rec["err"] = (r.stderr or "")[-300:]
        rec["sec"] = round(time.time() - t0, 1)
        if got is not None:
            a, b = norm(o.read_text(encoding="utf-8", errors="replace")), norm(got)
            if a == b: rec["status"] = "identical"
            else:
                sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
                same = sum(m.size for m in sm.get_matching_blocks())
                rec["status"] = "differs"; rec["same_lines"] = same; rec["stored_lines"] = len(a); rec["new_lines"] = len(b)
                diff = [l for l in difflib.unified_diff(a, b, lineterm="", n=0) if not l.startswith(("---", "+++", "@@"))]
                rec["diff"] = diff[:12]
        elif "status" not in rec: rec["status"] = "error"
        res.append(rec)
        out.write_text(json.dumps(res, indent=1), encoding="utf-8")
print("done", len(res))
