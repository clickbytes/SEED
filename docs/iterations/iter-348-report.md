# Iteration 348 · dependent solar and atmospheric splitting test

Status: complete

All 39 archived (+,+) crossings inside both NuFIT scalar atmospheric intervals miss the proposed JUNO solar interval [0.0000738,0.0000762] eV². The maximum solar splitting among them is 0.0000723653360515 eV². Four direct interval point controls, including that maximum, were removed by the dependent solar condition.

The continuous test over [256.25°,257.5°] used the exact relationship (DMS=r\,DMA). In each interval of r it intersected the common atmospheric window [0.002454,0.002576] eV² with DMS divided by r. It also bounded the reference mass squared divided by r directly against 9 times the reference scale divided by the JUNO interval. The test used the common normalized spectral interference to couple the two alignments.

The 180,000-box limit was reached. The pruned leaves were 8,430 by the direct solar-mass bound, 4,046 by common-mass bounds, 2,670 by the solar-angle gate and 2,531 by interference. There are 144,654 unsettled boxes, with a maximum depth of 17 among the visited boxes. The retained set spans the entire prescribed phase, ratio and reactor ranges, and its atmospheric sine-squared coordinate is contained in the outward interval [0.479,0.487] rounded to the shown precision, with exact endpoints in the saved work list. The continuous search neither proves exclusion nor produces a verified crossing satisfying both splitting requirements. The finite scalar screen does not stand in for a joint likelihood.

Reproduce with `python experiments/2026-12-11-iter348/dependent_splittings.py` using Python with SciPy. [Full output](../../experiments/2026-12-11-iter348/output-dependent.json) · [Unresolved work list](../../experiments/2026-12-11-iter348/remaining-dependent-queue.json.gz).
