# Iteration 110 report (2026-12-07): analysis of the history ledger

Plan: [`iter-110.md`](iter-110.md) (questions, the list R, measures and the reading rule written before the run). Script and output: `experiments/2026-12-07-iter110/analyse.py`, `output-iter110.txt`. Probe 144. Data: [`../history/`](../history/README.md). Descriptive only: one project, one analyst, 108 rows that are not independent, classes from my reading (the keyword rule agreed with them on 70% of the reports where it fired; iteration 109).

## Results against the registered expectations

| question | result | expectation | verdict |
|---|---|---|---|
| A. claims tested on new data (R, 18 rows) | 8 of 18 confirmed (44%) against 34 of 56 (61%) in the other rows; permutation P(share this low or lower) = 0.17 | R lower | direction as expected, **not distinguishable from chance** |
| B. lag of 22 recorded errors | median 0.5 iterations; 15 of 22 found within 1; rereading the output (14 events): median 0, longest 5; the five with lag over 5 were ended by a null or control (2), independent data (2), a held-out test (1) | rereading catches fast, long-lived errors need a null, independent or held-out data | **as expected** (n = 5 long-lived events) |
| C. share of gate_failed + corrected among decided rows | 53% (17 of 32) in iterations 1-36, 33% (9 of 27) in 37-72, 25% (6 of 24) in 73-108 | no clear fall | **contrary**: it falls |
| D. confirmed rows that stay unchanged, with the word "null" in plan or report | 20 of 29 (69%) against 6 of 13 (46%) without; Fisher p = 0.19 | reported only | not distinguishable from chance |
| E. what preceded the 10 corrections | previous iteration: 5 confirmed, 2 gate_failed, 2 infrastructure, 1 negative; overall frequency of confirmed is 39% | counts | no pattern visible (n = 10) |

## What the data support, and what they do not

1. **Supported (registered, as expected, small n): quick errors are caught by looking at the output; slow ones are not.** Fourteen of the 22 recorded errors were found by rereading the output of the same iteration (ten of them in the same iteration, lag 0; the longest lived five iterations). Every error that lived longer than five iterations (E05 analogy count, E06 and E07 the unit-fixed share, E08 recalled X-ray energies, E09 shared pieces across books) was ended by a step that adds information from outside the original run: a shuffled-domain or vocabulary null, a corpus not written by the project, or a held-out source. Two caveats: E05 started before the series (its lag of 24 counts from iteration 0 by convention), and the five events are few.
2. **Weak, in the expected direction, not above chance: replication on new data fails more often.** 44% against 61%; with 18 rows the P of 0.17 means this size of difference is common by chance. The seven gate failures in R are all frozen-rule or transfer tests (iterations 6, 8, 23, 40, 41, 75, 76). It is a reason to pre-register such tests, not evidence that they are harsher than others.
3. **Contrary to my expectation, and not explained by the data: the share of failed or corrected rows fell from 53% to 25%.** Three readings the ledger cannot separate: the project learned which claims to attempt; later gates were set against stronger nulls and less ambitious targets; the later iterations include more consolidation of results already found, and the owner's questions steered towards mappable material (constants, dimensions) where gates are easier to meet. This is a question for iteration 111, not a result.
4. **Not supported: "a null in the plan goes with claims that stay" (69% against 46%, p = 0.19), and no pattern before corrections.**

## Limits, restated

Classes are my reading; `null` is a word match, not a verified control; the error list holds only errors that were found (errors never found are invisible, so the catcher statistics describe what ended recorded errors, not what would end every error); every later iteration depends on earlier ones; the trigger column is approximate. Nothing here is a causal claim about "what improves results"; it describes how this project's recorded errors ended.

## For iteration 111

Candidate rules (registered expectation met): (i) every claim that a result is real gets a step with outside information (a null built before the run, data not written by the project, a held-out source) before it enters `findings/`; (ii) a same-iteration look at the raw output remains necessary for quick errors but is not enough for slow ones. Candidate questions (not rules): why the failure share falls over time; whether replication tests are harsher. Neither is added to `docs/methodology.md` as a rule.
