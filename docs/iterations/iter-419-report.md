# Iteration 419 · sensitivity of the local contact to the ee target

Status: complete

Increasing the common ee target from 2.95 to 3.05 meV moves the local equal-shift contact from 59.32879° to 58.69265° at the 255° anchor and from 61.78750° to 61.14775° at the 257.5° anchor. Centered sensitivities at 3 meV using ±0.01 meV are −6.36128 and −6.39746 degree/meV. Estimates from ±0.05 meV differ by no more than 0.00011 degree/meV. Both circle and spectrum constraints replay at each contact.

The result describes the local equal-shift branches, not experimental precision or a uniform guarantee for the finite ee window. The previous window enclosure at 57° was independently proved in 402.

Reproduce with `python experiments/2026-12-11-iter419/ee_sensitivity.py`. [Full output](../../experiments/2026-12-11-iter419/output-sensitivity.txt).
