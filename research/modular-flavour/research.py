"""research.py — minimal state + UCB bandit for experiment selection. No other infrastructure.

Usage:
  python research.py select [--hand] # ranked branches; default uses MEASURED rewards from results/records.jsonl (scoring.py); --hand = old hand-entered rewards
  NOTE: 'record' (hand-entered components) is DEPRECATED since 2026-12-15: add a measured record to results/records.jsonl instead.
  python research.py record ID BRANCH I P D C R F K [note]   # log an experiment reward (0-1 each)
Reward = .25I+.20P+.20D+.15C+.10R+.10F-.15K   (weights from master prompt; engineering values).
Selection score = mean_reward + c*sqrt(ln(N+1)/(n+1)) + priority_bonus - cost_penalty ;
branches with prerequisite_status != 'ready' are excluded; >=15% of picks must be 'alt' branches.
"""
import json, math, sys
S = "STATE.json"
W = dict(I=.25, P=.20, D=.20, C=.15, R=.10, F=.10, K=-.15)


def load(): return json.load(open(S))
def save(s): json.dump(s, open(S, "w"), indent=1)


def reward(**c): return round(sum(W[k] * c[k] for k in W), 4)


def measured_stats(path="results/records.jsonl"):
    """per-branch (n, sum) from script-computed rewards (scoring.py) — replaces hand-entered rewards (audit item 2, 2026-12-15)."""
    import scoring
    st = {}
    for r in scoring.load(path):
        n, t = st.get(r["branch"], (0, 0.0)); st[r["branch"]] = (n+1, t+scoring.score(r)[0])
    return st


def select(s, c=0.5, measured=True):
    br = {k: dict(v) for k, v in s.get("branches", {}).items()}
    if measured:
        ms = measured_stats()
        for k, b in br.items(): b["n"], b["sum"] = ms.get(k, (0, 0.0))
    N = sum(b["n"] for b in br.values())
    rows = []
    for k, b in br.items():
        if b.get("status") != "ready":
            continue
        mean = b["sum"] / b["n"] if b["n"] else 0.3          # optimistic prior for untried
        ucb = c * math.sqrt(math.log(N + 2) / (b["n"] + 1))
        score = mean + ucb + 0.02 * b["priority"] - 0.1 * b["cost"]
        rows.append((round(score, 3), k, b["n"], round(mean, 3), b["priority"], b["cost"], b.get("alt", False)))
    rows.sort(reverse=True)
    alt_picks = s.get("alt_picks", 0); picks = s.get("picks", 0)
    force_alt = picks >= 5 and alt_picks / max(picks, 1) < 0.15
    return rows, force_alt


def record(s, eid, branch, comp, note=""):
    r = reward(**comp)
    s.setdefault("reward_history", []).append({"id": eid, "branch": branch, **comp, "reward": r, "note": note})
    b = s["branches"][branch]; b["n"] += 1; b["sum"] += r
    s["picks"] = s.get("picks", 0) + 1
    if b.get("alt"): s["alt_picks"] = s.get("alt_picks", 0) + 1
    save(s); return r


if __name__ == "__main__":
    s = load()
    if sys.argv[1] == "select":
        rows, fa = select(s, measured=("--hand" not in sys.argv))
        print("force_alt:", fa)
        for r in rows: print(r)
    elif sys.argv[1] == "record":
        _, _, eid, br, *v = sys.argv
        comp = dict(zip("IPDCRFK", map(float, v[:7])))
        print(record(s, eid, br, comp, " ".join(v[7:])))
