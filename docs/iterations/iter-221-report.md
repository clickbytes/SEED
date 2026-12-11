# Iteracja 221 · pierwszy wspólny punkt na krzywej E17

Status: complete

Cel ustalono jako środek między wartościami reaktorowymi dwóch rozwiązań z 219. Przy fazie 105°, masie 3,000 meV i sin²θ23=0,447 odpowiada on sin²θ13=0,022704572 i wynikającemu z E17 sin²θ12=0,313327648.

| Ustawienie | Wynik wspólnego warunku zgodności (próg 1) | Największe odchylenie w jednostkach tolerancji celu (próg 1) | Ocena punktu |
|---|---:|---:|---|
| 102 | 0,718750 | 0,000033 | przechodzi |
| 120 | 0,873054 | 4,584506 | poza tolerancją celu |

Dla 120 otrzymano 2,995415 meV, a współrzędna stosunku kwadratów mas doszła do górnej granicy 0,0308. Wszystkie cztery obliczone wielkości zostały przeliczone w bazie fizycznej przy użyciu rekonstrukcji SVD/Takagi. Niepowodzenie z jednego punktu startowego pozostawia inne rozwiązania 120 otwarte. Kontynuację na granicy opisuje [iteracja 222](iter-222-report.md).

Reproduce with `python experiments/2026-12-11-iter221/e17_midpoint.py`. [Full output](../../experiments/2026-12-11-iter221/output-midpoint.txt).
