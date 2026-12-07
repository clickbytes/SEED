# Iteration 152 plan (2026-12-07): group phenomena by the shape of their dependence on the constants, not by field

Owner, 2026-12-07: "maybe our seed categorises the ingredients wrongly ... group the elements of our equation that make similar 2D and 3D plots; maybe there is a similarity we missed" (a direction, not a specification). Committed before the grouping is run. Probe 191. Described, not gated: no statistic is read as evidence; the step shows whether grouping by shape cuts across the fields of iteration 148.

## Data

The 22 by 32 exponent matrix of iteration 123 (revision 2): row i says how observable i changes when each input changes (d ln O / d ln input). Two observables with proportional rows make the same plot, up to scale, whatever constant is varied: that is the "same shape" of the owner's question, made exact.

## Rule (fixed now)

- Similarity of two observables: |cos| of the angle between their rows (the absolute value, because a quantity and its inverse, such as an energy and a length, make the same plot turned over).
- Two versions: (a) all columns; (b) without the column v/M_Pl, which in these rows mostly carries the unit (the mass dimension of the observable) rather than physics.
- Groups: connected components of the graph with an edge where |cos| ≥ 0.90.
- Reported: the groups, the field of each member (the fields of iteration 148), and every pair from different fields with |cos| ≥ 0.90 ("shared shapes across fields").

## Limits known before

22 observables chosen in iteration 123; first-order exponents around our world; threshold 0.90 is a choice; the exponents depend on the basis of the inputs (iteration 123, limits). Proportional rows can come from definitions (one observable built from another), which this step does not separate.
