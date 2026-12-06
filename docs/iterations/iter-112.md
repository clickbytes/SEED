# Iteration 112 plan (2026-12-07): how many dependency graphs are possible, and where does ours sit

Owner's question (paraphrased from Polish): the graph `[a, b] -> [c] => [d, e, f]` was an example; how many permutations (arrangements) are possible; do dependencies carry up and down scales less often; list all possibilities; is a root missing. This iteration answers the first part with exact counts and with one test; scale and direction are iteration 113; the list of possibilities is iteration 114.

## Part A. Exact counts (no data, arithmetic)

- Orderings of n nodes: n!. Labelled DAGs on n nodes (Robinson recurrence). Labelled DAGs with exactly one source (a "single seed"): count by the layer recurrence, and its share among all DAGs. Report for n = 5, 10, 28 (the number of independent inputs of iteration 106) and 59 (nodes of the ledger).
- **Gate A:** the recurrences equal a brute-force enumeration for n = 1 to 5 (all, and one-source). If not, nothing from Part A is reported.

## Part B. The choice of the "seed numbers" is not unique (bases)

For the atomic block (alpha, m_e and the eight constants built from them in `ledger.py`), each constant is a monomial in (alpha, m_e) once c, h, e are fixed by the SI. Count the pairs of the ten quantities from which all others follow (determinant of the exponent vectors not zero), by brute force. Then, for the whole ledger, count the sets of 28 inputs from which everything else follows, in two readings: (R1) every relation can be solved for any one of its variables; (R2) only definitions, relabellings and exact-by-construction relations can be inverted (dynamical relations M_Z, M_W, g_e, m_p, m_n are one-way). Exact count by dynamic programming over the relations; if the state space is too large, report the blocks only and say so.
Expectation written now: in R1 many bases exist (the arrow direction of an invertible relation is convention); R2 has far fewer. No gate; the numbers are the result.

## Part C. Shape of the observed graph against random graphs with the same in-degrees

Statistics of the 27 derived nodes of the ledger (exact SI constants excluded): longest chain, maximum out-degree, number of inputs that feed nothing (dangling), and the share of all edges that leave the five most-used inputs. Null: 10,000 random graphs in which every derived node keeps its number of parents and draws them uniformly from the other non-conventional nodes, cycles rejected.
- **Registered expectation:** the observed graph has hubs (maximum out-degree and the top-five share above the null's 97.5th percentile) and more dangling inputs than the null's mean. Gate: both hub statistics above the 97.5th percentile.
- Not tested: whether the hubs are physics or bookkeeping. The ledger is my construction: node choice, the relabelling nodes (Yukawas) and the definitions inflate degrees; so the test is also repeated with relabelling and definition edges removed (relations only), and both are reported.

## Limits written now

The ledger is a hand-built graph of 59 nodes, not a census of physics. Counts of graph spaces say how large the space of alternatives is, not that nature picks one of them at random. Scale transfer, direction of arrows and missing nodes are not tested here.
