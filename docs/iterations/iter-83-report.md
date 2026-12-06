# Iteration 83 report (2026-12-06)

Plan: [`iter-83.md`](iter-83.md). Output: `experiments/2026-12-06-iter83/output-iter83.txt`. Probe 123. Also added: `docs/leads.md` (the list of leads with failure criteria).

The rule parity(T) = (exponent of time + exponent of current) mod 2 reproduces **20 of 20** known time-reversal parities of the corpus classes (gate 100%: met). So the T-parity of a quantity is a function of its unit exponents.

## Consequence (logical, not measured)

Two quantities with equal units have equal T-parity under this rule, so any formula that is homogeneous in units is homogeneous in T-parity (equal integer exponents are equal mod 2). A T-grading therefore forbids nothing that units do not already forbid: **lead 10 is answered negatively for T-parity, as a second bookkeeping it adds no constraint.** I did not count formulas to show this; it follows from the rule, and a count would be zero by construction.

Not tested: space-inversion parity P, which needs vector or scalar character that formulas written in magnitudes do not carry. The rule also depends on Gaussian conventions for charge (the I exponent changes there); only SI-class names were checked.

## Next

```mermaid
graph TD
  I83([iter 83: T-parity = units mod 2, adds nothing]) --> I84[84 lead 7: which pi vanish with hbar and angular frequency]
  I84 --> I85[85 lead 2: minimal number of base dimensions, SI against Gaussian]
```
