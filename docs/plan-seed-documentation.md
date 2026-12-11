# SEED · graf planu dokumentacji

Ten plan porządkuje dokumentację projektu. Nie proponuje nowego wzoru SEED, nie zmienia rejestru zamrożonych przewidywań i nie awansuje wyników dopasowania na odkrycia. [Plan główny](plan-graph.md) pozostaje miejscem decyzji badawczych.

## Graf zależności · głębokość 5

Poziomy to **1 · strumień pracy → 2 · materiały wejściowe → 3 · artefakt → 4 · recenzja → 5 · odbiór**. Strzałka oznacza, że węzeł docelowy potrzebuje rezultatu węzła początkowego. Każdy strumień ma jednego właściciela, a odbiór prowadzi koordynator.

```mermaid
flowchart TD
  R["0 · Spójna dokumentacja SEED"]
  R --> A1["1A · Rdzeń i dekodery"]
  R --> B1["1B · Wyniki i dane"]
  R --> C1["1C · Procedura i wydanie"]
  A1 --> A2["2A · Źródła wzoru, bilans 28/33, konwencje"]
  A2 --> A3["3A · Definicja, katalog wejść, graf dekoderów"]
  A3 --> A4["4A · Kontrola liczenia, jednostek i kierunku zależności"]
  B1 --> B2["2B · Raporty, skrypty, dane i zakresy"]
  B2 --> B3["3B · FOUNDATION, synteza 102/120, ograniczenia i tropy"]
  B3 --> B4["4B · Odtworzenie kluczowych wyników i sprawdzenie zakresu"]
  C1 --> C2["2C · Rejestry, instrukcje agentów i zasady wersji"]
  C2 --> C3["3C · Procedura prób, indeks, przekazanie i changelog"]
  C3 --> C4["4C · Audyt linków, instrukcji, rejestrów i testów"]
  A4 --> Z["5 · Odbiór i gotowe przekazanie pracy"]
  B4 --> Z
  C4 --> Z
```

W praktyce A2, B2 i C2 można zacząć równolegle. **A3 ustala słownik**, z którego potem korzystają B3 i C3. **B4 dostarcza odsyłacze i zweryfikowane sformułowania**, bez których C4 nie odbiera podsumowania i przekazania. Usterka w recenzji wraca do właściciela artefaktu, a następnie do ponownego audytu. Nie zmieniamy klasyfikacji tylko po to, żeby zamknąć etap.

## A · Rdzeń, wejścia i drzewo

| Krok | Zadanie | Odbiór |
|---|---|---|
| A01 | Wyznaczyć stronę kanoniczną dla równania SEED i znaczeń symboli. Rozróżnić poszukiwane ziarno, bilans wejść, parametry modeli testowych i wielkości obserwowalne. | README daje krótką wersję i odsyła do [definicji](seed-function.md). Rozróżnienie między ziarnem, sprzężeniem Higgsa i stałą kosmologiczną jest zapisane wprost. |
| A02 | Odtworzyć bilans 28/33 z istniejących źródeł. Zbudować tabelę z polami ID, symbol, sektor, rola, konwencja, jednostka, wartość, źródło, data i dekodery korzystające z pozycji. | Każdy wiersz ma podstawę w źródle. Wątpliwość w liczeniu, wartość zależna od skali lub brak źródła są oznaczone jawnie. |
| A03 | Narysować osobne warstwy ziarna, praw, dekoderów i obserwabli. Każda krawędź ma typ, warunek stosowalności i źródło. Oddzielić znaną zależność od hipotezy o kierunku wyprowadzania. | Czytelnik może prześledzić od przykładowego wyniku do jego wejść. Zależności sektorowe nie są opisane jako wyprowadzenie całego SEED. |

## B · Wyniki, kandydaci i kryterium danych

| Krok | Zadanie | Odbiór |
|---|---|---|
| B01 | Opisać FOUNDATION jako osobny warunek modelowy. Zapisać F1 i F2, konwencję końca skali i wpływ progów. Oddzielić wyniki dla modelu bez nowych progów od wyników z progami. | Twierdzenie o tym samym odcięciu i dwóch progach wskazuje konkretne ustalone masy, sposób odtworzenia i rolę portalu. |
| B02 | Zestawić wyniki 102/120 w formacie **twierdzenie → zakres → dowód → czego nie wynika**. Oddzielić wspólną kinematykę, pełny próg modelu, certyfikat przedziałowy i test statystyczny. | Wykluczenie 28/29 ma przypisany cel, katalog i gałęzie projektora. Dwa kanały Majorany nie liczą się jako dwie niezależne fazy. |
| B03 | Utrzymać rejestr kandydatów kolejnych poziomów. Każdy ma mechanizm, wejście do zastąpienia, przewidywaną obserwablę, test obalający i zależności. Osobno rejestrować rodziny funkcji i permutacje. | Nowa masa lub faza z testu odporności nie zmienia kanonicznego ziarna. Brak wyniku i brak wykluczenia to dwa odrębne przypadki. |
| B04 | Dla każdej obserwabli zapisać, czy dane były użyte do wyboru, dopasowania czy sprawdzenia. Rozróżnić przedziały marginalne od wspólnej funkcji wiarygodności. | Przewidywanie prospective ma regułę decyzji zarejestrowaną przed dopasowaniem. Wynik retrospektywny nie zmienia [zamrożonego rejestru](predictions.md). |

## C · Procedura, recenzja i odbiór

| Krok | Zadanie | Odbiór |
|---|---|---|
| C01 | W aktywnej gałęzi zsynchronizować AGENTS.md i CLAUDE.md. Zapisać stały krok enumeracji, permutacji i złożeń, kolejność operacji, kryterium deduplikacji, budżet oraz zapis nieudanych prób. | Obie instrukcje wskazują ten sam proces i źródła. Nie duplikują treści raportów. |
| C02 | Każdy kluczowy wynik połączyć z planem, skryptem, zapisanym wynikiem, raportem i komendą odtworzenia. Przy otwartym rachunku zapisać dokładny punkt wznowienia. | Jest jasne, co można odtworzyć, co tylko sprawdzono próbkami i co nadal pozostaje nierozstrzygnięte. |
| C03 | Zaktualizować indeks, handoff, rejestr prób i changelog. Ustalić gałąź docelową oraz sposób wersjonowania zgodnie z polityką projektu. | Audyty i testy przechodzą albo mają zapisane wyjątki. Brak niezamierzonej zmiany przewidywań. Changelog rozdziela dokumentację od zmiany modelu. |

## Kolejność wykonania

1. Ustalić, która gałąź zawiera aktualne wyniki, i spisać źródła dla A02, B02 i C02. Nie odsyłać czytelnika do plików istniejących wyłącznie w lokalnym worktree bez wskazania wersji.
2. Opublikować razem definicję, tabelę 28/33 i pierwszy graf dekoderów. Recenzent sprawdza rachunek pozycji oraz oznaczenia wejść i wyników.
3. Na tym słowniku zbudować syntezę FOUNDATION i 102/120 oraz podpiąć rejestr kandydatów, prób i danych.
4. Recenzent z innego strumienia odtwarza co najmniej po jednym kluczowym wyniku z każdego toru i porównuje zakres z twierdzeniem w syntezie.
5. Koordynator zamyka audyt. Bez udokumentowanego źródła, komendy albo wyniku twierdzenie pozostaje otwarte. Sam plan nie zatwierdza wydania, zmiany wersji ani publikacji.
