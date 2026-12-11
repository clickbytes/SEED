# Iteration 228 · the effective Majorana phase needed at the target

Status: complete

At the exact central angles of 221 and over the full original splitting-ratio interval, the folded relative phase between the two terms in mββ must lie between 81.55863° and 85.91000° to give 2.999–3.001 meV. In units of meV the two term lengths are a = m3√rν sin²θ12(1−sin²θ13) and b = m3 sin²θ13. Then cosφ = (mββ²−a²−b²)/(2ab). Its derivative with respect to a is negative since mββ>b, and its derivative with respect to mββ is positive. Opposite endpoints therefore give the extremal folded phases.

The 102 witness in 221 gives 82.41886°. The 120 attempt in 222 gives 86.07985° at its own angles, which differ from the target angles. The phase calculation supplies a useful diagnostic for the profile. A proof of separation would still need a phase bound for 120 under the joint fit and angle tolerances.

Reproduce with `python experiments/2026-12-11-iter228/phase_from_mass.py`. [Full output](../../experiments/2026-12-11-iter228/output-phase.txt).
