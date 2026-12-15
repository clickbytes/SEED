# SEED — jak pracować wydajnie (CLAUDE.md / AGENTS.md)

Projekt: autonomiczne poszukiwanie wzorca generatywnego (prompt w `sources/CONTEXT.md`). Stan: `STATE.json`, wyniki: `FINDINGS.md`, odpowiedź robocza: `FINAL.md`, dziennik: `LOG.md`.
Python: `.venv/bin/python` (numpy, scipy, sympy, mpmath, networkx). 16 rdzeni, 30 GB, brak GPU. Git tylko lokalnie; nic nie wypychać bez pytania.

## Start sesji (5 min, nie więcej)
1. Przeczytaj `sources/CONTEXT.md` (skrót), ostatnie ~40 linii `LOG.md`, `STATE.json` -> `next_actions`, `closed`.
2. Nie powtarzaj zamkniętych gałęzi (`closed`) bez nowego mechanizmu.

## Protokół eksperymentu (obowiązkowy)
- Specyfikacja ZAMRAŻANA w docstringu skryptu PRZED uruchomieniem: hipoteza, wejścia, kryterium pass/fail, kontrole.
- Test modelu wymaga P < liczba obserwabli. Inaczej wynik jest z definicji niepredykcyjny.
- Kontrole: pozytywna (musi wyjść znany wynik) i losowa/look-elsewhere. Progi kontroli kalibruj na obliczeniu referencyjnym PRZED zamrożeniem.
- Kryteriów nie zmieniamy po fakcie. Błędy protokołu i bugi ujawniamy w `FINDINGS.md`, nie ukrywamy.
- Nagroda liczona skryptem (`scoring.py`, `build_records.py`) z mierzonych pól. Nie wpisujemy ocen ręcznie.
- Nigdy nie fabrykujemy dowodów. Nierozwiązany problem pozostaje nierozwiązany.

## Wydajność i koszt (ważne)
- Domyślnie pracuj SAM i uruchamiaj zwykłe skrypty (taniej). Wiele eksperymentów = partia skryptów w tle, potem JEDNA analiza zbiorcza.
- Agent tylko do pracy, której nie zrobisz szybko sam: pisanie dużego nowego kodu (sonnet, medium) lub dosłowna ekstrakcja danych z artykułów (haiku, high). Bez agentów „na zapas" i bez weryfikacji danych, których nikt jeszcze nie używa. Przed uruchomieniem agenta powiedz po co.
- Brief agenta: cel, pliki do przeczytania, jawne kryteria/testy, zakaz zmiany innych plików, limit odpowiedzi (<=20 linii). Wynik agenta zawsze weryfikuj niezależnie (przeliczenie, kontrola z JSON), zanim go użyjesz.
- Dane i równania z artykułów tylko dosłownie ze źródła (pdftotext + obraz), nigdy z pamięci. Wzór z pamięci to hipoteza.
- Skrypt zapisuje wyniki do `results/` ścieżką względem katalogu SEED (uruchamiaj z `SEED/`). Szybkie skrypty muszą dawać identyczny wynik przy ponownym uruchomieniu.
- Optymalizuj dopiero po pomiarze (profil). Gorąca ścieżka RGE to 39 ms, więc bez zmian.
- Infrastruktura do 20% budżetu. >=15% budżetu na gałęzie alternatywne.

## Dokumentacja (po każdym kroku)
`FINDINGS.md` (wynik + zastrzeżenia), `LOG.md` (jedna linia), `STATE.json` (iteracja, completed_experiments), commit lokalny z `-c user.name/-c user.email` (użytkownik prywatny: e-mail tylko do autorstwa git).
Uwaga na `pkill -f` (zabija własną powłokę): zabijaj po PID.

## Mapa wyników (stan 2026-12-15, po fazie 3: zob. FINAL.md "Phase 3 additions")
Brak kandydata SEED, klasyfikacja nierozstrzygnięta. Zamknięte: A4 Weinberg (tylko τ), S4 Model I, FOUNDATION w postaci tylko-SM, unifikacja tylko-SM, 19 modeli tau-only z census (0 ocalałych). 24 modeli n_nu=3: dopasowują się dopiero przy P=6 (niepredykcyjne). Koide: post hoc (N02-N04). Narzędzia gotowe: `census_modular.py` (186 modeli A4/S4), `D1_stage1_fit.py`, `scoring.py`.
Następne: baza gCP dla 24 modeli z n_nu=3, A5, F01 (`experiments/F01_spec.md`), rachunek informacji.
