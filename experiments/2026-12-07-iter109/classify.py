"""Hand classification of every iteration (rubric: docs/iterations/iter-109.md), merged with mechanical.csv.
Fields read by me from the iteration reports; the trigger for iterations 64-108 follows the order of the owner's messages in the
conversation and is approximate (the owner's messages are not dated in the repository)."""
import csv
from pathlib import Path
HERE = Path(__file__).parent; OUT = HERE.parents[1] / "docs/history"
OUT.mkdir(exist_ok=True)
O = {}
def put(outcome, *its):
    for i in its: O[i] = outcome
put("gate_failed", 1,4,6,7,8,16,23,31,32,33,35,36,40,41,52,58,59,62,75,76,78,95)
put("confirmed", 2,5,14,17,19,20,22,26,27,30,34,37,38,45,47,48,49,54,55,60,61,64,66,67,68,70,71,72,74,79,80,81,84,87,88,91,92,98,99,101,104,105)
put("corrected", 3,11,18,21,24,44,46,53,82,94)
put("negative", 9,10,12,13,51,83,97,102,107)
put("descriptive", 28,56,85,89,103,106)
put("infrastructure", 15,25,29,42,43,50,57,63,65,69,73,77,86,90,93,96,100,108)
put("none", 39)
assert set(O) == set(range(1, 109)), set(range(1, 109)) - set(O)
SURV = {2:"narrowed",5:"narrowed",14:"narrowed",17:"narrowed",19:"narrowed",20:"yes",22:"narrowed",26:"yes",27:"yes",30:"narrowed",34:"narrowed",37:"narrowed",38:"narrowed",
        45:"yes",47:"narrowed",48:"narrowed",49:"narrowed",54:"narrowed",55:"yes",60:"yes",61:"yes",64:"yes",66:"yes",67:"yes",68:"yes",70:"yes",71:"yes",72:"yes",74:"yes",
        79:"yes",80:"yes",81:"yes",84:"yes",87:"yes",88:"yes",91:"withdrawn",92:"narrowed",98:"yes",99:"yes",101:"yes",104:"yes",105:"yes"}
CATCH = {3:"rereading_output",11:"null_or_control",18:"null_or_control",21:"rereading_output",24:"null_or_control",44:"null_or_control",46:"independent_data",53:"held_out",82:"rereading_output",94:"rereading_output"}
def trigger(i):
    if i in (2,3,11,21,25,30,76): return "failure"
    if i in (44,45): return "review" if i == 45 else "owner"
    if i in (98,): return "owner"
    if 64 <= i <= 86: return "owner"
    if 87 <= i <= 102: return "hook"
    if 103 <= i <= 108: return "owner"
    return "plan"
mech = {int(r["iter"]): r for r in csv.DictReader(open(HERE / "mechanical.csv", encoding="utf-8"))}
cols = ["iter","title","commit_time","outcome","trigger","catcher","claim_survives","gate","null","independent","planted","post_hoc","erratum"]
with open(OUT / "ledger.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(cols)
    for i in range(1, 109):
        m = mech[i]
        w.writerow([i, m["title"], m["commit_time"], O[i], trigger(i), CATCH.get(i, ""), SURV.get(i, ""), *(m[k] for k in cols[7:])])
# error events: introduced, found, what, catcher; reconstructed from the reports and the negatives table (source in the last column)
E = [
 ("E01", 2, 3, "nuclei 'pass' used the answer's count (k = 7) as input", "rereading_output", "iter-03-report"),
 ("E02", 7, 7, "registered 'outermost orbital' rule picked 3d for Cu; plan mistake amended", "rereading_output", "iter-07-report"),
 ("E03", 10, 11, "near-integer null criterion fired for every target above 20", "null_or_control", "iter-11-report"),
 ("E04", 16, 21, "claim that s and p of the Moseley fit are degenerate", "rereading_output", "iter-21-report"),
 ("E05", 0, 24, "count of cross-domain classes read as evidence of unity", "null_or_control", "iter-24-report; negatives"),
 ("E06", 1, 44, "61% unit-fixed share read as a property of laws (equals a vocabulary null)", "null_or_control", "iter-44-report"),
 ("E07", 1, 46, "same claim, on an independent corpus: 26%, withdrawn", "independent_data", "iter-46-report"),
 ("E08", 14, 30, "Moseley energies entered from memory, unsourced", "independent_data", "iter-30-report"),
 ("E09", 47, 53, "shared pieces assumed to transfer across books", "held_out", "iter-53-report"),
 ("E10", 66, 66, "first exchange-symmetry check hung (symbolic simplify); replaced by numeric check", "rereading_output", "iter-66-report"),
 ("E11", 68, 68, "NaN crash in shuffled formulas; finiteness guard", "rereading_output", "iter-68-report"),
 ("E12", 70, 70, "plan text said p_z, physics gives p_y", "rereading_output", "iter-70-report"),
 ("E13", 78, 78, "redraw null counted a vanished coordinate as cyclic", "rereading_output", "iter-78-report"),
 ("E14", 78, 79, "probe number slip (119 vs 118)", "audit_script", "iter-79 notes; audit"),
 ("E15", 79, 79, "crash on zoo in shuffled expressions; guard", "rereading_output", "iter-79-report"),
 ("E16", 82, 82, "registered metric could not depend on the coefficient (design error)", "rereading_output", "iter-82-report"),
 ("E17", 85, 86, "wrong count sentence in the report", "rereading_output", "iter-86-report"),
 ("E18", 91, 94, "loader read E and I as constants: favourable external result retracted", "rereading_output", "iter-94-report"),
 ("E19", 95, 95, "two of three parsed Lagrangians mis-parsed (sin^2 argument absorbed the next factor)", "rereading_output", "iter-95-report"),
 ("E20", 99, 99, "first bonus transcription check compared rows in the wrong order (0 of 20)", "rereading_output", "iter-99-report"),
 ("E21", 107, 107, "decoder returned false formulas (1^huge); fixed by evaluating each formula", "null_or_control", "iter-107 notes"),
 ("E22", 76, 76, "signature mismatch after a CRLF-blind text replacement", "rereading_output", "iter-76-report"),
]
with open(OUT / "errors.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["id","introduced_in","found_in","lag_iterations","what","catcher","source"])
    for e in E: w.writerow([e[0], e[1], e[2], e[2] - e[1], *e[3:]])
from collections import Counter
print("outcomes:", dict(Counter(O.values())))
print("catchers of errors:", dict(Counter(e[4] for e in E)))
