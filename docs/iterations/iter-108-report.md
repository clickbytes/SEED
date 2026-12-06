# Iteration 108 report (2026-12-07)

Plan: [`iter-108.md`](iter-108.md). Documentation only; no measurement, so no probe row.

## Done

- `docs/README.md`: index of every page, grouped by use.
- `docs/timeline.md`: ten phases of the history with turning points and counts.
- `docs/owner-checkpoint.md`: rewritten for the current state (the previous version stopped at iteration 63).
- Status banners on eight historical pages (`concept`, `research-strategy`, `plan`, `next-steps`, `directions`, `roadmap`, `verdicts`, `leads`), each pointing to the current replacement.
- `docs/CHANGELOG.md`: entry for v0.16 (it was missing) and a corrected v0.17 entry.
- `docs/summary.md`: header, test count, probe count, findings list and the closing paragraph brought up to date.
- `scripts/audit_docs.py`: two new rules: every page in `docs/` must be listed in `docs/README.md`, and every `findings/F*.md` in `findings/README.md`.
- `docs/lessons.md` created as an explicit placeholder; its content comes in iteration 111.

## Gates

Audit clean (including the new rules); 101 tests pass; changelog has an entry for every tag v0.7 to v0.17 (the changelog has no entries for v0.1, v0.4 and v0.5; they are outside this gate and remain a gap). The status banner gate: all eight historical pages carry one.

## Not done

The `docs/iterations/` pages themselves were not edited; they are the record. The earlier docs still describe their own time; the banners say so.
