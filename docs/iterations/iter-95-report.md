# Iteration 95 report (2026-12-06)

Plan: [`iter-95.md`](iter-95.md). Output: `experiments/2026-12-06-iter95/output-iter95.txt`. Probe 132. Source: the nine fetched Wikipedia pages (1483 `<math>` elements in total).

## Yield of the registered rules

| step | count |
|---|---:|
| `<math>` elements | 1483 |
| of the form `L = ...` or `\mathcal{L} = ...` | 19 |
| dropped: more than one `=` | 2 |
| dropped: skip words (sum, integral, vectors, `\cdot`, ...) | 7 |
| dropped: no dotted token | 7 |
| passing the rules, parsed | **3** |

Three Lagrangians: the spherical pendulum, the central potential in spherical coordinates with a generic `V(r)`, the coupled pendulums with a spring. Coordinates: 7 in total (2 + 3 + 2).

## Result

- Cyclic coordinates found: `varphi` in the spherical pendulum, `varphi` in the central-potential Lagrangian, none in the coupled pendulums: the same as the hand transcription of iteration 92 (they are the same three Lagrangians). Gate 2 (redraw null) is **untestable**: 7 coordinates are below the 8 required.
- **The parse is partly wrong.** In two of the three, the mechanical parser read `\sin^2\theta\ \dot\varphi^2` as `sin(theta * v_varphi^2)^2` (the argument of the sine absorbed the next factor), so the printed Lagrangian is not the page's. The cyclic coordinate is still found, because `varphi` is absent in both readings, but the parsed forms are not faithful and I did not correct them by hand.
- The Lagrangian formulas on these pages are mostly vector, sum or field-theory forms (19 candidates, 7 skipped by the vector rules, 7 without a dotted token such as `L = T - V` or `L = L_A + L_B`), so the mechanical route yields 3. The 15 other formulas of iteration 92's remark are, by the rules, either skipped or not parseable.

## Status of the external-data branch

Node 9: executed mechanically on all Lagrangians that the registered rules and the parser admit: 3 of 19; no gate testable. Node 14: external formulas parsed (iterations 91, 94): F006 and F007 not confirmed, F008 untestable. Node 11: exact-limit instrument run on the external set (2 true relations behind 5 links, null maximum 5). What the external data permit has been run; the remaining requirement (a parser that reads vector and field Lagrangians, and dimension-annotated equations) is a data and engineering task beyond what these sources give, and I did not build a vector-notation parser.

## Next

```mermaid
graph TD
  I95([iter 95: parser admits 3 of 19 Lagrangians; one mangled; gate untestable]) --> I96[96 consolidation v0.14, summary and owner checkpoint]
  I96 --> D{owner: a source with dimensions per equation, or a Lagrangian list in machine-readable form}
```
