# Iteration 182 · a small reduced matching deformation erases the phase separation

The [registered sensitivity test](iter-182.md) varied the two off-diagonal charged-lepton entries by reciprocal factors exp(±η), preserving their product. Masses and mixing were recomputed for the same quark point. This explores one allowed direction in a reduced matching model. It does not derive η from SU(5) or assign it a probability.

| η width | Folded δ reached, 102 | Folded δ reached, 120 | Feasible common phase |
|---:|---:|---:|---:|
| 0.01 | 91.69°–115.84° | 88.00°–91.12° | no target in sampled envelopes |
| 0.02 | 90.75°–115.84° | 87.95°–92.36° | 91.55103° |
| 0.05 | 88.11°–115.83° | 87.82°–95.83° | 91.97133° |

At width 0.02, the common-phase witnesses have η=0.01804 and 0.01868, respectively, and gate scores 0.98252 and 0.99307 (both below one). Their phases differ by less than 2 × 10⁻⁷ degrees. The demonstration is constructive and independent of whether the extrema optimizer missed another solution. At width 0.01, the gap in the sampled intervals does not prove separation. The effective-mass ranges overlap at all three widths. The shared phase is a stress-test result, not a seal or a measured distinction.

This removes the numerical phase gap as a robust discriminator unless an underlying matching calculation restricts this direction. A compact operator search can still produce new predictions if it constrains the deformation and adds an observable with useful independent precision. No evidence bits were awarded. Run `python experiments/2026-12-10-iter182/matching.py`. [Full output](../../experiments/2026-12-10-iter182/output-matching.txt).
