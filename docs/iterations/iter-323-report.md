# Iteration 323 · phase rescue at fixed solar splitting

Status: complete

At 255°, 255.5° and 256° the registered root requires reactor sin² of 0.01962406, 0.02046618 and 0.02112849. The resulting reactor-only gate decreases from 2.50521 to 1.18553 but still exceeds unity. The other three tested phases did not produce a root using the nested sign-changing brackets. Missing brackets are not exclusions. The directional trend motivated the preregistered continuation in 325.

Reproduce with `python experiments/2026-12-11-iter323/rescue.py`. [Full output](../../experiments/2026-12-11-iter323/output-rescue.txt).
