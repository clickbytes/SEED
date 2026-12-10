# Iteration 171 · a conditional forecast for atmospheric neutrino mixing

The low-energy Cabibbo benchmark predicts **sin²θ23 = 0.40732 ± 0.01164**, or a central angle of **39.66°**. This assumes θe = θC and zero direct 1–3 rotations. A sum rule fixes the answer exactly once its two experimental inputs are given. This iteration therefore needs no search or fitted coefficients. The local registration `00feccc` precedes the calculation. E16 records a prospective test of a published idea.

| Input or check | Result |
|---|---|
| Reactor contribution to the uncertainty in sin²θ23 | 0.01124 |
| Cabibbo contribution | 0.00305 |
| Exact range from varying both inputs by one quoted error | 0.39314 to 0.42172 |
| Exact range from varying both inputs by three quoted errors | 0.36547 to 0.45121 |
| Older, correlated gadolinium-only determination | 0.41652 ± 0.01267 |
| Largest absolute identity residual in 4,096 complex matrix products | 8.9 × 10⁻¹⁶ |
| Standard deviation of 200,000 input draws | 0.01161, within 0.25% of linear propagation |

For s = sin θC and t = sin²(2θ13) on the small-angle branch, x = t(1−s²)/[s²(1+√(1−t))²]. The function increases with t and decreases with s, so opposite corners give the exact range over each rectangle. The rectangle varies individual marginal errors. The narrower quoted standard deviation uses their independence and linear propagation. The input errors omit any allowance for departures from the exact model equality. [CKM inputs](https://arxiv.org/html/2510.01312v2), [reactor input](https://arxiv.org/abs/2406.01007), [theoretical relation and RG discussion](https://arxiv.org/abs/2205.11531).

## What current data say

The central x is below each NuFIT 6.1 three-sigma interval. With IC24 and Super-Kamiokande, the lower limits are 0.435 for normal ordering and 0.439 for inverted ordering. Without Super-Kamiokande, IC23 gives 0.432 and 0.437. All four overlap the upper tail of the three-error input rectangle, whose upper limit is 0.451214. NuFIT includes reactor data. Intersections of marginal ranges supply neither a joint significance nor an independent confirmation. [NuFIT 6.1 table](https://www.nu-fit.org/sites/default/files/v61.tbl-parameters.pdf).

## What a new measurement can decide

E16 uses the first qualifying DUNE or Hyper-K beam analysis with new exposure, no external reactor constraint and coverage of both octants and both orderings. If its entire 99.7% allowed set lies above 0.4512138756, for instance, the frozen benchmark fails. All classification rules and the treatment of insufficient precision are in the [registered protocol](iter-171.md). The independently collected data and their release are pending.

Under the registered uniform-x reference, Gaussian propagated width and ideal measurement right on centre, the peak gross information is **5.10 bits**. With an independent measurement error of 0.015 it falls to 4.39 bits. Even the ideal case falls short of 10 net bits before charging for the family or trials. These are prospective upper limits within the specified comparison. No evidence bits are booked. This is a standalone sensitivity limit for E16.

From the repository root run `python experiments/2026-12-10-iter171/cabibbo_forecast.py` with NumPy. [Full output](../../experiments/2026-12-10-iter171/output-forecast.txt).
