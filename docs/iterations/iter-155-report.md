# Iteration 155 report (2026-12-07): the candidate SEED-10 form does not pay for its choices

Plan: [`iter-155.md`](iter-155.md), committed before any number was computed (commit ab97a25). Probe 194. Script and output: `experiments/2026-12-07-iter155/bits155.py`, `output-bits155.txt`.

The owner asked whether the new candidate (λ = 0 at the Planck scale, the Higgs as the inflaton, one modulus τ for the leptons) looks better or only needs a description. Scored by the framework's own condition 1 (net bits after the look-elsewhere charge):

| part | bits earned | charge for the family | net |
|---|---|---|---|
| λ = 0 at M_Pl, top mass | +3.05 (A), +3.35 (B), +4.09 (C) | log2 8 = 3.00 | +0.05 to +1.09 |
| inflation, n_s | +4.03 (Planck 2018), −1.33 (Planck + ACT 2025) | log2 74 = 6.21 or log2 193 = 7.59 | −2.18 to −8.92 |
| τ, sin²θ23 and δ | +5.97 (model 1), −1.24 (model 2) | log2 100 = 6.64 or log2 1000 = 9.97 | −0.67 to −11.20 |
| choosing three families after seeing which live | — | log2 C(9,3) = 6.39 | −6.39 |
| **total** | | | **best −8.15, worst −26.46** (without the last charge: −1.76 and −20.07) |

**Registered reading: the candidate does not pay for its choices.** Each part earns a few bits, because each prediction is loose (n_s within about ±0.004, the top mass within about ±0.8 GeV), and each part comes from a large family of published alternatives. Even the best part, λ = 0, earns only one bit net. (The prediction mean is 0.9633 rather than the 0.9635 written in the plan, a rounding of the same rule.)

## The way it could pay (described, not gated)

Rows sealed now are charged only log2 of the number of sealed rows (11, 3.46 bits), because they were written before the measurement. If the coming measurements land on the centres: top mass at a threshold scan ±0.1 GeV → +6.93 bits; r with ln r ± 0.3 → +3.11; δ inside one window of E8 → +2.99. Together +13.0, net **+9.6**: just below the bar from three measurements. So the candidate cannot be found by rescoring numbers already known; it can only be found by the envelope.

## What this says

The candidate looks better than the earlier leads in kind (mechanisms, two predictions written before the measurement), but not in the one number this repository uses to compare candidates. The answer to the owner's question: describing it is not enough, and testing it on known numbers is finished. What is left is to wait for the sealed predictions, and to look for a joint prediction (one rule fixing two future numbers at once) that would earn more bits than three separate ones.

## Limits

The ranges R and the family counts are choices; both ends are reported, and the reading holds at both. The modular family count was declared, not read. The τ data are the 2018 inputs printed in the paper. Uniform nulls favour narrow predictions; a log-uniform null for the top mass changes the λ bits by less than one. One analyst.
