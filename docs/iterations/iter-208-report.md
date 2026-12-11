# Iteration 208 · requirements for distinguishing the retained mass profiles

Status: complete

Scope update from [211](iter-211-report.md). The expanded catalogue contains feasible points in the former gap. These requirements therefore apply only to the restricted components of 207 and are not an experimental design target for separating the expanded classes.

The [registered estimate](iter-208.md) uses the stressed envelopes reached in [207](iter-207-report.md). The gap is 0.22975 meV. Symmetric additive allowances must each be below 0.11488 meV for those two enlarged bands to stay disjoint. With a midpoint classifier and Gaussian error, this corresponds to σ below 0.05861 meV for a two-sided 95% construction or 0.03829 meV for a three-standard-deviation construction. A symmetric multiplicative amplitude uncertainty on its own must stay below 3.962%. Statistical and theory errors share this margin.

For ideal signal-only Poisson counting the 3σ amplitude target corresponds to about 1,550 events near the upper gap boundary. This ignores background, efficiency and nuclear-factor uncertainty. Fixed germanium conversions from the LEGEND-1000 design imply half-lives of about 1.26×10²⁹–7.68×10²⁹ years at the two boundaries, compared with the cited 1.3×10²⁸-year discovery sensitivity in that design report. The nEXO design projection of 1.35×10²⁸ years is a 90% confidence sensitivity for xenon. Its nuclear factors are different. [LEGEND-1000 design](https://arxiv.org/abs/2107.11462) · [nEXO design projection](https://arxiv.org/abs/2106.16243).

These numbers specify conditional requirements and do not assign an achievable sensitivity or claim that the alignment profiles are rigorous. No forecast or evidence bits were booked.

Reproduce with `python experiments/2026-12-11-iter208/sensitivity.py`. [Full output](../../experiments/2026-12-11-iter208/output-sensitivity.txt).
