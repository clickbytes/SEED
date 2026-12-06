# Iteration 14 report (2026-12-06)

Plan: [`iter-14.md`](iter-14.md). Output: `experiments/2026-12-06-iter14/output-iter14.txt`. Probes 059-060.

| Node | Result | Gate |
|---|---|---|
| 14A1 Kepler | best of 87,964 shapes is `n^(3/2)`; max deviation 0.10%; p = 0.0033 (300 nulls, the smallest value this run can give); held-out Neptune predicted 164.9 y against 164.8 y (0.06%) | **pass**, and a meaningful one |
| 14A2 Moseley | best shape `4 + n^3/(n+3)` (5 leaves): max deviation 0.19%, p = 0.0033 | **pass by the registered gate, but the gate was weak** |

## Reading

- **Kepler is a clean positive control on real data.** The exponent 3/2 is recovered from seven planets with three-significant-digit data; runner-ups are nearby exponents with 10 to 30 times the error, and the held-out planet is predicted within 0.06%.
- **Moseley exposes a limit of the instrument.** `(Z - 1)^2` is the textbook law, and with one scale it fits the 19 K-alpha energies to 1.03% (median 0.21%). The search prefers `4 + n^3/(n+3)`, 0.19% maximum deviation, which has no physical meaning: it is an interpolant. The data are better than the law (screening is not exactly 1 and varies with Z, relativistic corrections enter), so a shape that is physically wrong can fit better than one that is approximately right. The registered gate (p < 0.01 and < 3%) cannot distinguish the two, so this "pass" is reported as **a failure of the gate design**, not a success of the instrument.
- **Rule for the future (registered now):** a law recovered by the search counts as a recovery only when (a) the shape agrees with the reference form within the data's noise (as with Kepler), or (b) it has no more leaves than the reference and fits as well. A winner with more leaves than the known law and a physically unreadable form is reported as an interpolant. Under this rule: Balmer, Kepler recovered; Moseley interpolant.
- The K-alpha energies were entered from memory (about 0.1% precision) and **not sourced**; the Moseley conclusions above depend on them only through the claim that (Z - 1)^2 misses by about 1%, which also follows from the known screening constant not being 1.

## Next

```mermaid
graph TD
  I14([iter 14 done]) --> B1[15B1 add a leaf-count penalty: rank shapes by error + bits, rerun Moseley, Titius-Bode, Balmer]
  I14 --> B2[15B2 owner checkpoint document: state, three decisions, what each choice costs]
  I14 --> B3[15B3 CLI to rerun every experiment: seed experiments list and seed experiments run <name>]
  I14 --> B4[15B4 one more real dataset: Rydberg series of hydrogen-like ions Z = 1..4 with sourced wavelengths]
  B1 --> G{penalised search picks the textbook law for Moseley}
  B4 --> R15[iteration 15 report, PR]
  B2 --> R15
  B3 --> R15
  G --> R15
```
