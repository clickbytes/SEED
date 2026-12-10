# Iteration 186 · E17 records a shared CSD2 forecast

Both rank-two CSD2 alignments have the same normalized null direction. A unitary first-two-family charged-lepton correction preserves its tau probability, so **T = |Uτ1|² = 1/6** in the exact benchmark. This also survives the determinant-preserving matching deformation tested in 182. A separate hypothetical unitary tilt of the tau row up to one degree expands T to [0.1538634498, 0.1798759988]. This is a geometric stress interval, without an estimate of actual running. [Original model](https://arxiv.org/pdf/1808.09364).

| Assumptions with the existing mixing-angle ranges | Enclosing CP windows |
|---|---|
| Exact T = 1/6 | 61.67°–120.29° and 239.71°–298.33° |
| One-degree stress interval | 48.16°–135.14° and 224.86°–311.84° |

These are interval enclosures over three marginal angle ranges, rounded outward. They do not form confidence intervals for δ. The exact window excludes phases and still overlaps the old NuFIT range, as required for registration. The classical central-angle solutions are 101.09° and 258.91°. One hundred thousand random angle draws and complex tau tilts passed the enclosure checks. [NuFIT reference](https://www.nu-fit.org/sites/default/files/v61.tbl-parameters.pdf).

E17 is frozen locally for the first qualifying independent DUNE or Hyper-K release. Its target is the joint observable T rather than the displayed marginal phase windows. The experimental release must supply joint information, with both orderings and octants permitted, under the [registered protocol](iter-186.md). This is a forecast for fresh exposure within an established CSD2 mechanism. Existing agreement, local registration, and the geometric stress interval earn no discovery bits. No qualifying new measurement has been evaluated.

Run `python experiments/2026-12-10-iter186/invariant_forecast.py`. [Full output](../../experiments/2026-12-10-iter186/output-invariant.txt).
