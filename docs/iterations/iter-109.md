# Iteration 109 plan (2026-12-07): the history ledger, with the classification rules written before they are applied

Goal: one row per iteration (1 to 108), so that iteration 110 can ask what preceded corrections and what made results survive. The ledger is data; no claim is made in this iteration.

## Two kinds of fields

**Mechanical (computed by `build_ledger.py` from the files, no judgement):**
- `gate`: the plan or report contains a registered-in-advance phrase (regex: `gate`, `written before`, `written now`, `written first`, `registered`, `pre-regist`).
- `null`: contains `null` or `relabel` or `shuffl` or `permut`.
- `independent`: contains `independent`, `held-out`, `frozen`, `external`, `Wikipedia`, `authors' units`, `second corpus`, `second source`, `bonus`.
- `planted`: contains `planted` or `recall`.
- `post_hoc`: the report contains `post hoc` or `post-hoc`.
- `erratum`: the report contains `erratum`, `flaw`, `bug`, `mis-parsed`, `design error`, `discarded`, or `wrong`.
- `probes`: number of probe rows whose text cites this iteration (by the id range recorded in the report, when stated).
- `commit_time`: time of the merge commit of the iteration's pull request.
- `plan_file`, `report_file`: present or absent.

**By reading (my judgement, rubric fixed here):**
- `outcome`, exactly one of:
  - `confirmed`: a registered gate or control was met and the result stayed in the record;
  - `gate_failed`: a gate registered for a hoped-for result was not met (an honest negative);
  - `negative`: a search or test whose intended reading is that nothing was found, reported with power;
  - `corrected`: this iteration found an error in an earlier claim or in its own instrument, or withdrew or narrowed an earlier claim;
  - `descriptive`: counts, maps, censuses or lists with no gate;
  - `infrastructure`: tools, documentation, audit, data acquisition, no claim.
- `trigger`, exactly one of: `plan` (the next node of an existing plan), `owner` (a question or instruction from the owner), `failure` (a previous failure or gap), `review` (the critical review or a review comment), `hook` (a goal-hook feedback).
- `catcher` (only for `corrected` rows): `null_or_control`, `independent_data`, `held_out`, `audit_script`, `rereading_output`, `owner`, `review`.
- `claim_survives` (only for rows whose outcome is `confirmed`): whether the claim is still in `findings/` or the summary without a later correction; `yes`, `narrowed`, `withdrawn`.

## Checks on the classification

- A second pass: a keyword-only rule (any of `withdrawn`, `narrowed`, `erratum`, `retract` in the report means `corrected`; `not met` or `gate not` means `gate_failed`; `no match`, `none found`, `negative` means `negative`) is applied to the same reports; the agreement between the rule and my reading is reported with its disagreements listed. Low agreement means the ledger is subjective and the analysis says so.
- 20 randomly chosen rows (seed fixed in the script) are re-read after the first pass; the number I change is reported.
- Iterations with no report (only a plan or neither) are marked and excluded from the outcome counts.

## Limits written now

One project, one analyst, 108 rows, steered by one owner; no row is independent of the others (later iterations respond to earlier ones); classification rests on my reading. The ledger supports description and hypotheses for iteration 110, not causal claims.
