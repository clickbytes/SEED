"""scoring.py — OBJECTIVE research-utility score computed from MEASURED fields only (no hand-entered components).
Record schema (one JSON object per experiment in results/records.jsonl):
  id, branch, valid (bool: all frozen controls passed and no undisclosed protocol flaw), outcome in {falsified,supported,inconclusive,reproduction},
  z_miss (sigma by which a pre-registered pass criterion was missed; for falsified), options_closed, options_total (discrete options of the declared grammar excluded / total),
  pred_skill in [0,1] (1 - mean z^2 model / mean z^2 matched random baseline, on HELD-OUT observables with P<n_obs; else 0), gain_bits (information gain vs free-parameter baseline),
  dchi2_hyp (|chi2 difference| between competing hypotheses, if a head-to-head test), reproduced in {byte,tol,none}, cpu_seconds.
Components (all in [0,1], definitions fixed here):
  I = options_closed/options_total
  P = pred_skill
  D = 1-exp(-dchi2_hyp/20)
  C = clip(max(gain_bits,0)/30)
  R = {byte:1, tol:0.5, none:0}
  F = 1-exp(-z_miss/5) if outcome=='falsified' else 0
  K = clip(cpu_seconds/3600)
reward = valid * (0.25 I + 0.20 P + 0.20 D + 0.15 C + 0.10 R + 0.10 F - 0.15 K)   (weights from the master prompt; engineering values)
"""
import json, math

W = dict(I=.25, P=.20, D=.20, C=.15, R=.10, F=.10, K=-.15)
clip = lambda x: max(0.0, min(1.0, x))


def components(r):
    g = lambda k, d=0.0: r.get(k) if r.get(k) is not None else d
    I = clip(g("options_closed")/g("options_total", 1.0)) if g("options_total") else 0.0
    P = clip(g("pred_skill"))
    D = clip(1-math.exp(-g("dchi2_hyp")/20))
    C = clip(max(g("gain_bits"), 0)/30)
    R = {"byte": 1.0, "tol": 0.5}.get(r.get("reproduced"), 0.0)
    F = clip(1-math.exp(-g("z_miss")/5)) if r.get("outcome") == "falsified" else 0.0
    K = clip(g("cpu_seconds")/3600)
    return dict(I=I, P=P, D=D, C=C, R=R, F=F, K=K)


def score(r):
    c = components(r)
    raw = sum(W[k]*c[k] for k in W)
    return round((1.0 if r.get("valid", False) else 0.0)*raw, 4), c


def load(path="results/records.jsonl"):
    return [json.loads(l) for l in open(path) if l.strip()]
