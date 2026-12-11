# Iteration 417 · separate phase derivatives at contact

Status: complete

On the ee circle branch at each contact, the derivative of the ee square with respect to the light-column phase is nonzero. Analytic implicit differentiation therefore determines how that phase must move. The two independent inherited-phase derivatives of the signed eμ difference are approximately (−3.7414,−3.0256) and (−3.7464,−3.0165) meV/radian at the two anchors. They agree with both finite-difference widths to within 6×10⁻⁹ meV/radian. Their sum recovers the common-shift slope of 413.

The strict negative signs imply that in a neighborhood on the retained first-column branches the gap is minimized at the positive cap in both shifts, so allowing unequal nearby shifts does not give a smaller gap. The mass curvature on that corner is positive and the local contact persists. Neither local argument rules out different circle branches or disjoint parameter regions at a smaller cap.

Reproduce with `python experiments/2026-12-11-iter417/separate_phases.py`. [Full output](../../experiments/2026-12-11-iter417/output-separate.txt).
