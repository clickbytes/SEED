# Iteracja 223 · dwa punkty z katalogu kwarkowego przekazane do testu neutrin

Status: complete

Odtworzono pojedynczą próbę diagnostyczną zespołu Q z ziarnem 22003. Wszystkie 216 kombinacji z 220 dostało te same 2048 punktów jednostkowych, łącznie 442 368 wywołań warunku zgodności. Rekordy przechodzące z 209 i 216 obejmowały 19 różnych kluczy (operator, znaki, ustawienie, odbicie, pierwiastek). Tym razem przeszły dwa kolejne klucze w tej samej znanej klasie (3, 9/2, 1/6), w ustawieniu 120. Obydwa wykorzystują ten sam punkt siatki o indeksie 557, dodatnie odbicie i pierwiastek 1. SVD/Takagi i ponowne obliczenie wspólnego warunku potwierdziły oba rozwiązania. Ich przewidywania są bliskie, ale mierzalna w rachunku różnica wyklucza utożsamienie ich bez dowodu symetrii.

| Znaki | Gate startu | δ startu | mββ startu | mββ po próbie osiągnięcia celu 221 | Maks. odchylenie w jednostkach tolerancji |
|---|---:|---:|---:|---:|---:|
| (+,−) | 0,939878 | 108,793319° | 2,813993 meV | 2,982669 meV | 17,331 |
| (−,−) | 0,939878 | 108,791443° | 2,814129 meV | 2,982687 meV | 17,313 |

W obu nowych próbach stosunek mieszania ciężkiego partnera do jego masy zbliżył się do granicy 2 (1,999936 i 1,999945). Z wcześniejszego startu 120 w 222 ograniczający był stosunek kwadratów mas neutrin. W kolejnym profilu trzeba więc rejestrować oba ograniczenia. Rozszerzenie listy osiągniętych kluczy do 21 oraz chybienie celu z dwóch nowych startów są wynikami retrospektywnego przeszukiwania tej parametryzacji. Osiągalność wspólnego celu przez ustawienie 120 pozostaje otwarta.

Reproduce with `python experiments/2026-12-11-iter223/catalogue_handoff.py`. [Full output](../../experiments/2026-12-11-iter223/output-handoff.txt).
