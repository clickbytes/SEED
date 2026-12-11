# Iteration 262 · reflected phase target, partial completion

Status: complete

The verified fallback evaluates the exact mixing target and compares rounded scalar phase projections. The original 105°±0.1° band lies outside the two published normal-ordering scalar ranges, 114°–405° and 125°–365° modulo 360°. Its reflected band 255°±0.1° lies wholly inside both ranges. Keeping the solar, reactor and atmospheric angles fixed, the E17 tau probability is 1/6 to numerical precision at both phases. This reflection follows from the cosine term in the kinematic identity. [NuFIT parameter table](https://www.nu-fit.org/sites/default/files/v61.tbl-parameters.pdf)

The archived triple could not be retrieved. Direct web access to the named NuFIT TByes-NO and TBoff-NO compressed archives failed, the sandbox shell network request failed, and the escalated request was aborted. No joint or triple score is reported. The planned reflected SLSQP search was not run in this iteration. Thus the reflected phase is compatible with the released scalar range, and the angle identity is verified, while a full quark-linked witness at this fixed numerical target requires a separate fit. No projection was summed or treated as new evidence.

Reproduce with `python experiments/2026-12-11-iter262/reflected_control.py`. [Full output](../../experiments/2026-12-11-iter262/output-reflected.json).
