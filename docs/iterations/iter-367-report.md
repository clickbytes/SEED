# Iteration 367 · isolate the narrow same-direction phase equation

Status: complete

The narrow (+,+) branch is now continuously excluded for a common mass of 3 meV over phase [254.9°,255.1°], the original angle, ratio and reactor gates, and the original scalar atmospheric union [0.002450,0.002592] eV². This conclusion composes the prior pruned cover of 331, 340 and 358 with a completed proof over the projection of all remaining 358 boxes. No solar-splitting cut was used.

The remaining alternative requires identical normalized tau directions at fixed ratio. The imaginary part of their unnormalized cross product with one direction conjugated must vanish, and its real part cannot be negative. Interval differentiation and parametric interval Newton steps contract the tau probability at fixed ratio whenever the derivative excludes zero. For the mass test, the exact E17 condition supplies the solar angle as an implicit function. Interval derivatives in reactor coordinate and phase move the lower mass bound to the corresponding interval extremes, allowing the entire E17 solution between them. The 120 mass alone suffices on these remaining identical-direction points.

The cover visited 62,309 boxes. It removed 18,795 leaves by the direction inequality, 5,782 by an empty Newton intersection, and 6,578 by the atmospheric mass window. There were 1,466 nonempty root contractions, seven archived point controls, and zero unresolved boxes. The maximum permitted reference mass is 3.0389310687832882 meV. The smallest certified lower bound among the remaining mass-pruned boxes is 3.038931169540334 meV. For those boxes this also gives the conservative atmospheric-splitting upper bound 0.002449999837539 eV² at common mass 3 meV, strictly below 0.002450 eV². That last bound concerns the residual projected boxes, while the exclusion of the whole narrow domain uses the earlier pruning chain.

The signed distinction can still be erased in the different wider domain studied in 331 if the extra conditions are removed. This round does not enlarge the phase band or make an experimental likelihood claim.

Reproduce with `python experiments/2026-12-11-iter367/isolate_tau.py` using Python with SciPy. [Full output](../../experiments/2026-12-11-iter367/output-isolation.json).
