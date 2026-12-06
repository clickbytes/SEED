# Iteration 48 report (2026-12-06)

Plan: [`iter-48.md`](iter-48.md) (measure, null and gate written first). Output: `experiments/2026-12-06-iter48/output-iter48.txt`. Probe 094. Corpus: the 100 Feynman formulas, written as 1,257 tokens (8,841 bits).

| reading | dictionary entries | tokens after | bits saved | null (100 relabellings, mean, 95% interval) |
|---|---:|---:|---:|---|
| (a) any sub-expression | 38 | 960 | 1,736 (19.6%) | 432 [321, 564] (5.0%), z = +20 |
| (b) entries of at least 4 nodes | 11 | 1,121 | 826 (9.3%) | 4 [1, 23], z = +113 |

Reading (b) was added after (a) because the first entries of (a) include bare reciprocals (`1/pi` x20, `1/epsilon`, `1/T`, `1/kb`), which are a property of how division is written (a power of -1), not of the physics.

Gate (real above the null's 97.5th percentile; first three entries attributable): **met** in both readings.

## The dictionary of reading (b)

| entry | uses | known principle |
|---|---:|---|
| `1/sqrt(1 - v**2/c**2)` | 6 | Lorentz factor |
| `1/(exp(h omega/(2 pi T kb)) - 1)` | 3 | Planck / Bose-Einstein occupation factor |
| `1/sqrt(1 - u**2/c**2)` | 2 | Lorentz factor (second velocity symbol) |
| `1/(1 - v/c)` | 2 | Doppler / retarded-time factor |
| `B mom/(T kb)` | 2 | magnetic energy over thermal energy (Boltzmann) |
| `1/(1 - alpha n/3)` | 2 | Clausius-Mossotti-type depolarisation factor |
| `(x2 - x1)**2` and `(y2 - y1)**2` | 2, 2 | Euclidean distance (rotation invariance) |

## Reading

- With a null that preserves tree shapes and quantity popularity, a dictionary of 11 pieces shortens the independent corpus by 9% (826 bits), against 4 bits for relabelled formulas. This is the first measurement in the repository that shows, with a null and on data the analyst did not write, that **the laws are compressible by a small set of reusable pieces**.
- The pieces are the textbook generators: the Lorentz factor, a thermal occupation factor, a Boltzmann argument, a distance. Nothing unexplained, again; but the measurement now shows *how much* sharing there is (9% of the description) and *which* pieces carry it, which is the content the early "ZIP" idea was after.
- Two cautions. (1) Pieces repeat partly because laws are derived from each other (the Lorentz factor appears in six laws that are all consequences of one transformation); the compression counts derived laws as separate formulas, so the 9% is an upper bound on shared *independent* structure. This is iteration 49. (2) Token cost uses a flat log2(alphabet) per token, a crude code; the null shares this crudeness.

## Next

```mermaid
graph TD
  I48([iter 48: 9% of the description is reusable pieces]) --> I49[49 derivation graph: collapse laws that derive from one parent, re-run the dictionary on the independent ones]
  I49 --> I50[50 consolidation: findings F005 with the measured numbers, summary, graph]
```
