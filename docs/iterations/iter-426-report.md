# Iteration 426 · sharpen contrast via the mean squared modulus

Status: complete

On the identical 4,096 tiles and with identical sign assumptions to 425, the directed lower bound on the eμ modulus gap improves from 2.9945 to 4.4757 meV, rounded downward. No tile was removed or narrowed.

The two squared moduli have common mean S because conjugating the electron interference changes the sign-sensitive term and preserves its real part. The ordinary modulus gap is the squared-modulus difference divided by the sum of both moduli. Concavity of square root bounds that sum by 2√S. The proof encloses S from the shared oscillation inputs and the two massive-column probabilities, with a conservative phase cosine enclosure. It is conditional on common ee and opposite interference signs, with the original 425 rectangle. Neither existence of full SEED fits nor a physical rate follows from this conditional contrast.

Reproduce with `python experiments/2026-12-11-iter426/mean_bound.py`. [Full output](../../experiments/2026-12-11-iter426/output-mean.txt).
