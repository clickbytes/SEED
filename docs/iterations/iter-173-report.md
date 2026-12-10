# Iteration 173 · none of the four restricted SU(5) textures passes both checks

The [registered benchmark](iter-173.md) transports the low-energy ratios directly to the two-family texture, lets the down sector supply the entire Cabibbo angle, and assumes the zero 1–3 lepton sum rule.

| Published rows | Central Q | Q over the input box | Central sin²θ23 | Lower sin²θ23 bound |
|---|---:|---|---:|---:|
| 1, 2 and 4 | 10.98286 | 10.8990–11.0634 | 1.6542 | 1.3209 |
| 3 | 11.39770 | 11.2768–11.5185 | 0.41254 | 0.3009 |

The target Q interval is [10.25, 10.91]. The first group grazes its edge but violates the physical maximum of sin²θ23 even across the input box. For H=E E† and positive H22−H11, tan θe is bounded above by |H12|/(H22−H11), by the eigenvector equation for the heavier eigenvalue. The reactor measurement and exact lepton sum rule then give the lower atmospheric bound. Row 3 misses the mass target and would need a −7.17% correction in Q at the centre. This is a joint feasibility screen. It does not exclude alternatives with up-sector rotation, nonzero 1–3 rotations or significant matching corrections. [Texture catalogue](https://iris.sissa.it/retrieve/dd8a4bf7-1bf6-20a0-e053-d805fe0a8cb0/article.pdf) · [Mass inputs](https://arxiv.org/html/2510.01312v2) · [Reactor input](https://arxiv.org/abs/2406.01007) · [Exact sum rule](https://arxiv.org/abs/2205.11531).

The first instrument run exposed a missing factor r in the written Q expression. The correction follows from yμ ye = p r and Q = r yμ/ye, so Q = yμ²/p = (T+√(T²−4p²r²))/(2p). With that correction the direct SVD verified the reconstruction, determinant and Q at the centre and 4,096 sampled points. The bound is monotone in T and antitone in r. The registered input box and overlap rule were kept. No bits or prospective prediction are awarded.

Reproduce with `python experiments/2026-12-10-iter173/su5_screen.py`. [Full output](../../experiments/2026-12-10-iter173/output-screen.txt).
