# SEED · plan decyzyjny trzech zespołów

[Synteza rundy i zakres wniosków](iterations/round-224-255.md)

**Najważniejsze rozróżnienie to wspólne okno obserwabli a dokładnie wspólny punkt centralny.** Oba ustawienia osiągają okno z dodatnim zapasem. Przy dokładnie centralnych kątach, fazie i stałej skali rachunek przedziałowy wyklucza docelowe okno masy dla 120 na całym wyjściowym przedziale stosunku kwadratów mas. Kolejna kontrola bada, jak daleko od środka sięga wykluczenie. Równolegle sprawdzamy odporność katalogu kwarkowego i warunki niezależnego testu prognoz. [Rachunek przedziałowy](../experiments/2026-12-11-iter252/output-enclosure.txt)

Korzeń ma głębokość 0. Każda pełna ścieżka przechodzi przez **1 — zespół, 2 — pytanie, 3 — test, 4 — kryterium recenzji, 5 — decyzję**. Przekazania pracy między zespołami i powroty po nowej informacji są opisane osobno. Dzięki temu głębokość nie zależy od liczby powtórzeń. Stan wykonania dotyczy lokalnej gałęzi badawczej.

| Zespół | Zakres odpowiedzialności | Co przekazuje koordynatorowi |
|---|---|---|
| N · neutrina | Osiągalność punktów na krzywej E17 dla ustawień 102 i 120 | Współrzędne rozwiązań, odchylenia od celów, ograniczenie blokujące następny krok |
| Q · kwarki | Kompletność katalogu kombinacji i bezpieczne usuwanie niedopuszczalnych gałęzi | Wersję maski, listę zachowanych kombinacji i odtworzone kontrprzykłady lub wykluczenia |
| F · FOUNDATION i prognozy | Wspólne założenia, schemat masy, niezależność danych i reguły E1–E18 | Kartę zależności, dane kwalifikujące się do testu i ocenę według zamrożonej reguły |

## Graf główny

```mermaid
flowchart TD
  S["0 · Które rozróżnienia SEED przeżywają kontrolę?"]
  S --> N["1 · N / neutrina"]
  S --> Q["1 · Q / kwarki"]
  S --> F["1 · F / FOUNDATION i prognozy"]
  N --> N2["2 · Czy ustawienia osiągają wspólny punkt?"]
  N2 --> N3["3 · Profil E17 przy wspólnych celach"]
  N3 --> N4{"4 · Oba rozwiązania przechodzą rekonstrukcję?"}
  N4 -->|tak| N5a["5 · Zapisz punkt wspólny i profiluj jego otoczenie"]
  N4 -->|brak pary| N5b["5 · Nowe starty lub ograniczenie analityczne"]
  Q --> Q2["2 · Które kombinacje wymagają obliczeń?"]
  Q2 --> Q3["3 · Odtwórz maskę i sprawdź pełny warunek zgodności"]
  Q3 --> Q4{"4 · Kontrprzykład, nowe rozwiązanie czy granica?"}
  Q4 -->|kontrprzykład| Q5a["5 · Cofnij wadliwe wykluczenie i sprawdź zależne wyniki"]
  Q4 -->|nowe rozwiązanie| Q5b["5 · Przekaż rozwiązanie do N"]
  Q4 -->|brak rozstrzygnięcia| Q5c["5 · Zawęź przedziały i oznacz otwarte przypadki"]
  F --> F2["2 · Co naprawdę testuje pomiar?"]
  F2 --> F3["3 · Powiąż prognozę z założeniami i pochodzeniem danych"]
  F3 --> F4{"4 · Zgodny schemat, nowa ekspozycja i właściwy zakres?"}
  F4 -->|tak| F5a["5 · Zastosuj zamrożoną regułę i zapisz wynik"]
  F4 -->|brak danych| F5b["5 · Zachowaj prognozę z jawnym warunkiem wznowienia"]
```

## Stan i sposób podejmowania decyzji

| Stan | Wniosek z przeglądu koordynatora | Następna zależna decyzja |
|---|---|---|
| **Wykonano** · 220 | Dla danego zakresu CKM, z i mieszania z partnerem ciężkim poprzednie ograniczenia wraz z nierównością dla mniejszego pierwiastka zostawiają najwyżej 216 kombinacji. | Każdy nowy zakres wejść musi przejść ponowny test maski Q, zanim N użyje go do oceny rozróżnialności. [Dowód i zakres](iterations/iter-220-report.md) |
| **Wykonano** · 221 | Dla δ=105°, mββ=3,000 meV i sin²θ23=0,447 wybrano sin²θ13=0,022704572. E17 daje sin²θ12=0,313327648. Ustawienie 102 osiągnęło cel. | Zachować 102 jako kontrolę dodatnią i opublikować pełne współrzędne także przy każdej zmianie optymalizatora. [Wynik](iterations/iter-221-report.md) |
| **Wykonano** · 222 | Dla 120 po dojściu do granicy stosunku kwadratów mas (0,0308) ruch wzdłuż tej granicy dał 2,995547 meV przy tolerancji 0,001 meV wokół 3,000. | Nadać priorytet innym rozwiązaniom startowym i klasom 120. Osiągalność tego punktu pozostaje otwarta. [Wynik](iterations/iter-222-report.md) |
| **Otwarte** · pomiar | Cele 221–222 wybrano na podstawie zapisanych rozwiązań. E17 ma osobną regułę dla nowej ekspozycji. | Przekazać rzeczywiste nowe dane do F według reguły zapisanej przed ich publikacją. [Reguła E17](iterations/iter-186.md) |
| **Wykonano** · 223, Q → N | Ponowny skan przekazał dwie nowe kombinacje znaków 120. Po niezależnym przeliczeniu oba starty przeszły do testu 221 i dotarły blisko limitu mieszania ciężkiego partnera 2. | W następnym profilu 120 śledzić jednocześnie ograniczenie mieszania oraz stosunku kwadratów mas neutrin. [Wynik przekazania](iterations/iter-223-report.md) |

## Trzy rozwinięcia grafu

### Plan N · gdzie ustawienia neutrinowe dają wspólne wyniki?

```mermaid
flowchart LR
  S["0 · SEED"] --> N["1 · Neutrina"]
  N --> N0A["2 · Geometria E17"]
  N0A --> N0B["3 · Rozwiąż równanie dla kąta słonecznego"]
  N0B --> N0C["4 · Kontrola do 10⁻¹²"]
  N0C --> N0D["5 · Przekaż dopuszczalny cel lub popraw konwencję"]
  N --> N1A["2 · Wspólny punkt 102 i 120"]
  N1A --> N1B["3 · Wiele startów w tych samych warunkach"]
  N1B --> N1C["4 · Pełny gate i każda tolerancja"]
  N1C --> N1D["5 · Zachowaj parę albo eskaluj do profilu"]
  N --> N2A["2 · Wspólny odcinek"]
  N2A --> N2B["3 · Profil masy wzdłuż krzywej E17"]
  N2B --> N2C["4 · Pokrycie klas i granic"]
  N2C --> N2D["5 · Oznacz przecięcie albo certyfikuj lukę"]
  N --> N3A["2 · Niezależna obserwabla"]
  N3A --> N3B["3 · Spis danych użytych w selekcji"]
  N3B --> N3C["4 · Kowariancja i błąd modelu"]
  N3C --> N3D["5 · Przekaż prognozę do F albo szukaj innego kanału"]
```

| 2 · pytanie | 3 · test | 4 · recenzja | 5 · decyzja zależna od wyniku |
|---|---|---|---|
| Co dopuszcza sama geometria E17? | Rozwiąż równanie dla sin²θ12 przy zadanych δ, sin²θ23 i sin²θ13. | Podstaw wynik do jawnego wzoru PMNS na prawdopodobieństwo tau. Dla punktu 221 odchylenie od 1/6 wynosi około 3×10⁻¹⁷, przy progu kontroli 10⁻¹². | Kontrola zdana → przekaż cel do obu modeli. Niezgodność → sprawdź konwencję fazy i kolejność wartości własnych przed dalszym szukaniem. |
| Czy 120 osiąga punkt 102? | Powtórz dokładne cele 221 z zapisanych punktów wewnętrznych 215 i 219 oraz brzegowych 221 i 222. Zachowaj operator, η=0, pierwiastek, tolerancje i próg zgodności 1. Pierwsza proponowana partia obejmuje maks. 12 różnych startów po 100 aktualizacji. | Oddziel wynik fizycznego warunku zgodności od odległości do celu. Niezależnie odtwórz PMNS, masę i kąty dla każdego trafienia. Punktem kontrolnym jest zapisane rozwiązanie 102. | Para trafień → zapisz wspólny punkt i sprawdzaj otoczenie. Same niepowodzenia → przejdź do innych dopuszczonych klas i profilu masy przy ustalonych kątach. |
| Jaki odcinek krzywej jest osiągalny? | Dla obu ustawień zrób pilotaż na 9 ustalonych z góry wartościach sin²θ13 między świadkami 219. Przy stałych δ i sin²θ23 wyznacz sin²θ12 z E17. Profiluj mββ i stosunek kwadratów mas. Rozszerzenia katalogu bierze się z Q. | Zapisz klasy, granice parametrów, miejsca bez pokrycia i niepewność numeryczną każdego brzegu. Profil z η różnym od zera otrzymuje osobne oznaczenie i zakres. | Pokrycie → mapa osiągniętych wspólnych punktów. Luka → podział na przedziały i próba ścisłego ograniczenia; dopiero pełne pokrycie zakresu uprawnia do wykluczenia. |
| Który pomiar wnosi nową informację? | Prześledź, które kąty i masy wykorzystano przy wyborze klasy. Dla proponowanej wielkości walidacyjnej zdefiniuj wybór danych przed dopasowaniem. | Sprawdź wspólną kowariancję, zależność od E17 i możliwe systematyki. Dla efektywnej masy beta lub sumy mas sprawdź, czy oba ustawienia dają różne wartości przy tym samym widmie masowym i odpowiednich wagach mieszania. | Rozróżnialna, niezależna prognoza → F rejestruje regułę. Wspólna prognoza obu klas → zachowaj ją jako test całej rodziny. |

Budżet startów i liczba punktów profilu to propozycje kolejnej rundy. Przy mieszaniu skal i różnej cenie rekonstrukcji raportujemy osobno liczbę wywołań i koszt. Odchylenie masy ustawienia 120 w ostatnim świadku wynosi −0,004453 meV, a kąta reaktorowego −0,00003859 w sin²θ13. Jednoczesny brak trafienia obu celów wyznacza miejsce dalszego profilowania. [Kontrola](iterations/iter-222-report.md)

Do recenzji profilu dodano dwa niezależne sprawdzenia algebraiczne. Suma mas i efektywna masa beta mają tę samą postać dla obu ustawień przy wspólnych wejściach. Z kolei zakres 81,497117°–85,968588° dla względnej fazy składników mββ jest warunkiem koniecznym przy zadanych kątach i masie, z uwzględnieniem tolerancji. Cztery zapisane próby 120 są poza nim. Nowe punkty mogą wejść do tego zakresu, więc ocena dotyczy dotychczasowych prób. [Masy](iterations/iter-227-report.md) · [Faza](iterations/iter-229-report.md)

Odtworzony skan 225 pokrył 108 kombinacji ustawienia 120 na wspólnej siatce. W 221 184 wywołaniach znalazł 28 punktów przechodzących pierwotny warunek zgodności. Żaden nie osiągnął trójki celów 219. W dwunastu dalszych dopasowaniach dla alternatywnych operatorów również nie było trafienia. Zapisany punkt dodatni z 219 nadal daje zgodność. Wynik skanu uzasadnia priorytet dla udokumentowanej klasy przy dalszym profilowaniu i pozostawia otwartą osiągalność w innych klasach.

Profil 224 zmienił rozpoznanie ograniczeń. Najlepszy punkt 120 dał 2,99824759 meV przy wąskim celu kątowym i fazowym. Niezależne przeliczenie wykazało, że osiągnął dokładnie górną granicę stosunku kwadratów mas. Mieszanie z ciężkim partnerem ma w tym punkcie zapas około 0,063, a kąt słoneczny wykorzystuje 92,8% dodatniej tolerancji. Kolejna próba sprawdza więc granicę masową razem z tolerancją kąta słonecznego. [Profil](iterations/iter-224-report.md)

**Decyzja po 232.** Ustawienie 120 osiąga wspólne okno celu, z masą 2,999317809 meV i wynikiem warunku zgodności 0,915853. Trzy kąty są bardzo blisko brzegów tolerancji. W grafie aktywna jest teraz gałąź N5a. Najpierw sprawdzamy zapas wewnątrz tolerancji, a osobno możliwość trafienia centralnej masy 3,000 meV. [Raport](iterations/iter-232-report.md)

**Rozszerzenie grafu po 233–234.** Skan alternatyw przechodził przez pełne okno 221, podczas gdy wcześniejszy 225 testował trzy cele 219. Żaden z późniejszych wyników nie wyklucza klas spoza głównej. W niezależnej kontroli 234 wszystkie 14 punktów 224 dało te same wyniki przy rekonstrukcji z parametrów fizycznych. [Alternatywy](iterations/iter-233-report.md) · [Recenzja](iterations/iter-234-report.md)

**Rozszerzenie po 235–237.** Dla 120 otrzymano dodatni zapas tolerancji także po oddaleniu punktu od dolnej granicy masy i od górnej granicy stosunku kwadratów mas. Ustawienie 102 osiąga środek i osiem testowanych narożników z dodatnim zapasem względem ograniczeń. Dla 120 dokładne 3,000 meV potwierdzono w analizie z tolerancjami poszerzonymi o 23,1%. Te próby wskazują różną lokalną geometrię dopasowań. Wciąż nie wyznaczają minimalnego poszerzenia ani pełnych obszarów obu ustawień. [Zapas 120](iterations/iter-235-report.md) · [Czułość](iterations/iter-236-report.md) · [Kontrola 102](iterations/iter-237-report.md)

**Kontrola równoczesna po 238–239.** Zweryfikowany punkt 120 daje dodatni wspólny zapas około 0,947% dla ośmiu ograniczeń w zastosowanej normalizacji. Zapas do dolnej granicy masy wynosi około 9,47×10⁻⁶ meV. Zmiana absolutnej normalizacji o około 0,023% wystarczyłaby warunkowo do centrowania innego, zapisanego punktu z 232. Jest to osobna próba czułości względem pierwotnego założenia skali. [Wspólny zapas](iterations/iter-238-report.md) · [Skala](iterations/iter-239-report.md)

**Rozgałęzienie Q po 241.** Test na tych samych współrzędnych dał nowe trafienie dla znaków (+,+). Zmiana pierwszego znaku może zmienić decyzję w wąskim oknie masy nawet przy podobnym wyniku głównego warunku zgodności. Każdy z czterech kluczy pozostaje osobny. [Próba](iterations/iter-241-report.md)

### Plan Q · jak rozpoznać dozwoloną część katalogu?

```mermaid
flowchart LR
  S["0 · SEED"] --> Q["1 · Kwarki"]
  Q --> Q0A["2 · Maska kombinacji"]
  Q0A --> Q0B["3 · Odtwórz 896 → 448 → 240 → 216"]
  Q0B --> Q0C["4 · Zachowane rozwiązania kontrolne"]
  Q0C --> Q0D["5 · Zatwierdź lub popraw filtr"]
  Q --> Q1A["2 · Nowe dopuszczalne kombinacje"]
  Q1A --> Q1B["3 · 216 × 2048 wspólnych punktów"]
  Q1B --> Q1C["4 · Niezależna rekonstrukcja obu trafień"]
  Q1C --> Q1D["5 · Przekaż do N lub zachowaj otwarte"]
  Q --> Q2A["2 · Znaki i fazy"]
  Q2A --> Q2B["3 · Równy budżet na gałąź"]
  Q2B --> Q2C["4 · Porównaj gate i koszt obliczeń"]
  Q2C --> Q2D["5 · Przekaż świadka albo zawęź przedziały"]
  Q --> Q3A["2 · Inna klasa operatora"]
  Q3A --> Q3B["3 · Profiluj najlepsze nietrafienia"]
  Q3B --> Q3C["4 · Wspólny budżet i odtworzony wynik"]
  Q3C --> Q3D["5 · Przyjmij klasę lub zanotuj brak trafienia"]
```

| 2 · pytanie | 3 · test | 4 · recenzja | 5 · decyzja zależna od wyniku |
|---|---|---|---|
| Czy maska sprawdza każdą kombinację pod właściwym kluczem? | Policz 29 klas, w tym 2 z równymi współczynnikami. Zredukuj kolejno 896 → 448 po odbiciu → 240 po teście 212 → 216 po teście 220. | Cztery kontrole z 211 muszą zachować Q, fizyczne z, mieszanie i pełny warunek zgodności. Oddziel 30 zapisów z powtórzeniami od 19 różnych kluczy z 209/216. | Wszystko odtworzone → dopuść maskę. Jakikolwiek utracony kontrolny punkt → cofnij konkretny filtr i odtwórz liczenie. [Dowód](iterations/iter-220-report.md) |
| Czy poza znanymi kluczami występują dopuszczalne kombinacje? | Odtwórz ziarno 22003, 2048 wspólnych punktów na kombinację. Zapisz osobno ustawienie, znaki, odbicie i pierwiastek. | 442 368 wywołań, dwie trafione kombinacje dla tego samego indeksu siatki. Odtworzone gate ≈0,939878. | Dwa potwierdzone starty → N. Z katalogiem 209/216 mamy 21 różnych potwierdzonych kluczy w tym porównaniu. Brak trafienia w innym kluczu pozostawia go otwartym. [Kontrola](iterations/iter-223-report.md) |
| Czy wyniki zależą od klasy, znaków lub połowy fazy? | Profiluj klasę (3,9/2,1/6), ustawienie 120, oba zestawy znaków z 223. Propozycja pierwszego budżetu to 2 zestawy znaków × 2 połowy fazy × 3 ziarna, populacja 80, 240 pokoleń. Porównanie algorytmów wymaga tego samego zakresu i kosztu. | Sprawdź Q∈[10,25;10,91], z∈[0,13;0,42], mieszanie ≤2, pełny gate ≤1 i niezależną rekonstrukcję. Oddziel cel osiągnięcia gate od szczegółowego celu E17 z N. | Nowe rozwiązanie → N z pełnymi współrzędnymi. Utrzymująca się granica → przedziały Q i mieszania lub inny operator. Obie połowy fazy służą do badań katalogu; cel δ=105° w N leży tylko w pierwszej. |
| Którą alternatywę sprawdzić, gdy znana klasa się wyczerpie? | Dla triady pozostawionej w 218 sprawdź (9/2,9,1/6) w 120 przed (3,6,1/6). Dla osobnego celu znalezienia czwartej klasy pierwszeństwo ma bliskie trafienie (6,1/2,6) z 217. | Porównuj minima uzyskane tą samą metodą w tym samym budżecie. W 217 dla (6,1/2,6) wartości 1,113514 i 1,129873 były osiągniętymi wynikami. | Zaplanuj maks. trzy starty alternatywne na pierwszy test. Przekroczenie budżetu → zapisz najlepsze wyniki i niesprawdzone znaki. Wykluczenie wymaga naruszenia udowodnionej granicy. [Wynik 217](iterations/iter-217-report.md) |

### Plan F · czy wynik rozstrzyga uprzednio zdefiniowaną prognozę?

```mermaid
flowchart LR
  S["0 · SEED"] --> F["1 · FOUNDATION i prognozy"]
  F --> F0A["2 · F1 i masa topu"]
  F0A --> F0B["3 · Odtwórz E1 / E2 / E14"]
  F0B --> F0C["4 · Schemat, wspólne wejścia i błędy"]
  F0C --> F0D["5 · Oceń jeden wspólny warunek lub odłóż ocenę"]
  F --> F1A["2 · F2 i koniec skali"]
  F1A --> F1B["3 · Oblicz βλ dla ustalonego widma"]
  F1B --> F1C["4 · Kontrola skali i niepewności"]
  F1C --> F1D["5 · Podaj resztę lub otwórz audyt konwencji"]
  F --> F2A["2 · Nowe pole i próg"]
  F2A --> F2B["3 · Sprawdź niezależną obserwablę"]
  F2B --> F2C["4 · Czy ogranicza pozostałe parametry?"]
  F2C --> F2D["5 · Test widma albo rodzina dopuszczalna"]
  F --> F3A["2 · E16, E17 i E18"]
  F3A --> F3B["3 · Sprawdź pierwszą kwalifikującą się ekspozycję"]
  F3B --> F3C["4 · Pełna informacja wymagana przez regułę"]
  F3C --> F3D["5 · Oceń według rejestru albo pozostaw otwarte"]
```

Agent F rozdzielił cztery ścieżki. Każdy wiersz rozwija poziom 1 (zespół F) aż do decyzji na poziomie 5.

| 2 · pytanie | 3 · test | 4 · recenzja | 5 · decyzja zależna od wyniku |
|---|---|---|---|
| Co mierzy F1, czyli λH=0 na ustalonym końcu skali? | Powiąż E1 (masa biegunowa topu), E2 (αs) i E14 (masa w schemacie MS-bar) z tym samym warunkiem. Dla pomiaru progowego odtwórz konwersję schematu i wspólne niepewności. | Dla zapisanego przypadku E2 różnica w samym αs to 4,0σ, a pełny budżet daje T=1,68. F sprawdza pochodzenie składników błędu i powiązanie z E1. | Pełny budżet i właściwy pomiar → oceniaj wspólny test topu według rejestru. Niekompletna kowariancja → zachowaj wyniki warunkowe i wpisz brakujące informacje. [Rejestr](predictions.md) |
| Czy F2, czyli βλ=0, zachodzi w określonym modelu? | Odtwórz bieg dla zapisanego widma i końca skali. Punkty kontrolne z projektu to +1,3×10⁻⁴ w SM przy spełnionym F1 oraz +7,0×10⁻⁵ w analizie z jednym dodatkowym polem. | Zmiana konwencji końca skali przesuwa krytyczną masę F1 o ok. 0,03 GeV, a wartość βλ o czynnik ok. 1,9. Raport musi zawierać schemat, widmo, progi i niepewności. | Zgodny rachunek → podaj resztę F2 i jej niepewność. Niezgodny → zbadaj implementację i czułość na zakres. Hipoteza styczności przy swobodnej skali ma własną rejestrację. [Założenia](foundation.md) |
| Który wynik odróżnia wariant z dodatkowym polem? | Porównaj widma przy budżecie transferu do λH równym 0,0019. Ustal, czy nowa wielkość niezależnie ogranicza masę lub sprzężenie dodatkowego pola. | Oddziel dosłownie pusty zakres energii od widma, którego wpływ mieści się w budżecie. Sprawdź liczbę pozostających parametrów po spełnieniu F1. | Niezależnie ograniczony próg → nowy test z określonym widmem. Swobodna rodzina → raportuj dozwoloną rodzinę i brak jednoznacznej masy. [Mapa prognoz](sealed-rows-map.md) |
| Czy nadeszły dane kwalifikujące się dla E16, E17 lub E18? | Sprawdź identyfikator ekspozycji, daty i postać opublikowanej informacji według właściwej reguły. E16 wymaga analizy wiązkowej bez ograniczenia reaktorowego, E17 wspólnego obszaru mieszania, E18 bezpośredniej analizy izospinowej z zachowanymi niejednoznacznościami. | Dla E17 odrzucenie wymaga braku punktu T=1/6 dla normalnego uporządkowania w skalibrowanym obszarze 99,7%. Dla E18 sprawdź rozłączność zbioru 99,7% z [88,4°,89,3°]. Dla każdej prognozy zastosuj także jej osobne warunki precyzyjnej zgodności. | Spełniona reguła → zapisz wynik w odpowiednim wierszu. Wspólna ekspozycja E16/E17 → zapisz zależność. Brak kwalifikacji lub niejednoznaczna decyzja → pozostaw otwarte z podaną przyczyną. [E16](iterations/iter-171.md) · [E17](iterations/iter-186.md) · [E18](iterations/iter-192.md) |

Budżet pierwszej rundy F obejmuje jeden audyt zależności E1/E2/E14, jeden rachunek kontrolny F2 dla każdej zadeklarowanej konwencji oraz kartę kwalifikacji dla każdego nowego zbioru danych, kiedy zostanie zgłoszony. Wynik F z obecnego przeglądu dotyczy zależności między prognozami w repozytorium. Rozpoznanie nowych publikacji i automatyczny monitoring są odrębnymi działaniami.

W danych L11 wszystkie sześć mas ciężkich odtwarza relacja seesaw z zapisanym sprzężeniem Yukawy i ustaloną masą lekką. Maksymalna różnica wynosi 0,043% i mieści się w zaokrągleniach. Dla tej tabeli nie ma podstaw, by masę i sprzężenie traktować jako dwie niezależne prognozy. Sprawdzenie przenosi się na sprzężenie portalu skalarnego i jego reakcję na zmianę konwencji końca skali. [Rachunek](iterations/iter-243-report.md)

Na sześciu zapisanych punktach połączenie portalu i sprzężenia Yukawy odróżnia wpływ progu od wpływu końca skali. We wszystkich ośmiu porównaniach skończonych wyznacznik zmian logarytmicznych pozostaje różny od zera po rozszerzeniu danych o błąd zaokrągleń. To uzasadnia następną kontrolę rozdzielczości pomiarowej dla tej siatki. [Zakresy portalu](iterations/iter-245-report.md) · [Test kierunków](iterations/iter-247-report.md)

### Odpowiedzialność między zespołami

- **Q → N.** Każde przekazanie zawiera operator, znaki, odbicie, indeks pierwiastka, ustawienie, zakres parametrów oraz współrzędne fizyczne. N powtarza pełny warunek zgodności. Każdy zweryfikowany punkt w uprzednio wykluczonym obszarze wstrzymuje stosowanie danej wersji maski i uruchamia przegląd zależnych raportów.
- **N → Q.** Jeśli rozwiązanie zatrzymuje się na granicy, N przesyła aktywną nierówność i jej zapas. Q bada, czy ograniczenie wynika z algebry w całym zadanym zakresie, czy z wybranego startu. Nowy parametr lub poszerzenie zakresu dostaje osobny protokół.
- **N/Q → F.** Do oceny prognozy F dostaje listę wielkości użytych w selekcji i dopasowaniu. Powtórzenie obliczenia przez drugą implementację jest kontrolą rachunku. O przyroście dowodowym decyduje osobno pochodzenie danych, koszt poszukiwania i reguła rejestru.
- **Koordynator → projekt.** Po teście zapisuje wejścia, tolerancje, próby, zużyty budżet, najlepszy punkt, niezależne przeliczenie, wynik ujemny i decyzję. Nowy pomiar, kontrprzykład albo zmiana zakresu uruchamia przegląd zależnych węzłów. W repozytorium pozostają zarówno raport pierwotny, jak i późniejsza korekta.

### Reguły zakończenia

Jeden zweryfikowany punkt wspólny wystarcza do wykazania lokalnej zgodności w zadanej tolerancji. Rozdzielenie dwóch ustawień w całym obszarze wymaga ograniczenia obejmującego wszystkie dopuszczone przypadki. Wyczerpany budżet daje wynik „otwarte” wraz z listą niesprawdzonych przypadków. O odkryciu można mówić po spełnieniu kryteriów projektu, w tym progu ponad 10 bitów netto i świeżego niezależnego potwierdzenia. [Kryteria projektu](framework-core.md)

### Kolejność najbliższej rundy

1. **Równoległy start.** N otwiera profil mββ dla ustawienia 120 przy tolerancjach fazy i kątów z 221. Q przygotowuje manifest kombinacji, ze wskazaniem, które mają już świadków we wnętrzu lub na granicy. F zapisuje użyte obserwable i wspólne wejścia.
2. **Pierwsza recenzja.** Q i N porównują rozwiązania 219 oraz 223. W tabeli każdego punktu zachowują zapas do obu ograniczeń: rν≤0,0308 i mieszanie ciężkiego partnera ≤2. Ustawienie 102 służy jako kontrola dodatnia. Koordynator porównuje punkty przy identycznym celu i tolerancjach.
3. **Rozwidlenie.** Po pełnym trafieniu z 120 przejść do szerokości wspólnego obszaru. Jeśli największa osiągnięta masa pozostaje poniżej dolnego końca celu (2,999 meV), priorytetem jest ograniczenie górne na możliwą masę przy zadanych kątach. Jeśli profile rozchodzą się również po stronie kątów, zachować wspólny profil wszystkich reszt. Każda ocena luk wymaga odnotowania części katalogu nadal bez pokrycia.
4. **Zamknięcie rundy.** Agent innego toru przelicza najlepsze punkty z parametrów fizycznych. Koordynator aktualizuje grafikę, mapę, rejestr prób i przekazanie pracy. Następny wolny numer to iteracja 224, próba 263. Poziomy grafu opisują decyzje, a numer iteracji dostaje konkretny zarejestrowany eksperyment.

### Stan decyzji po iteracji 254

Aktualizacja N po 253. Przy stałej skali i pierwotnym zakresie stosunku kwadratów mas ustawienie 120 wykluczono w centralnym prostokącie o 1/4 szerokości kątowej i fazowej. Istnieje niezależnie odtworzony punkt w prostokącie o około 0,89235 pierwotnej szerokości. Dolna i górna granica opisują odpowiednio dowód wykluczenia i pojedynczy świadek osiągalności. Ustawienie 102 przechodzi w samym środku. [Wykluczenie](iterations/iter-253-report.md) · [Punkt 120](iterations/iter-235-report.md) · [Punkt 102](iterations/iter-237-report.md)

| Tor | Wniosek oparty na odtworzeniu | Granica wniosku |
|---|---|---|
| N | Istnieją punkty 102 i 120 w tym samym oknie i z dodatnim zapasem. Dla 102 odtworzono też środek. Kompensowane zmiany η w otoczeniu centrum kątów nie dały poprawy masy dla 120. [238](iterations/iter-238-report.md) · [237](iterations/iter-237-report.md) · [246](iterations/iter-246-report.md) | Dokładny wspólny środek przy stałej skali i pierwotnych warunkach pozostaje otwarty. |
| Q | Nierówności dla 216 kombinacji pozostają ważne przy progu z≥0,12 i oryginalnym zakresie CKM. Dla punktów odniesienia nie można utożsamić wszystkich znaków. [244](iterations/iter-244-report.md) · [241](iterations/iter-241-report.md) | Objęcie szerszej przestrzeni dyskretnej rachunkiem granic nie zastępuje przeszukania szerszych przedziałów ciągłych. |
| Q · decyzja po 254 | Pierwotny warunek zgodności zachowuje zakres CKM, a każda z 27 zachowanych klas spełnia z≥0,14766331. Poszerzenie przedziałów wejściowych i obniżenie progu do 0,12 nie zmienia więc zbioru punktów spełniających pierwotny warunek zgodności. [Dowód](iterations/iter-254-report.md) | Wynik dotyczy właśnie tego poszerzenia i pierwotnego warunku CKM. Dla zmiany warunku zgodności albo niższego progu potrzebny jest odrębny rachunek. |
| F | Końcowa skala silnie zmienia sprzężenie Yukawy. Masa ciężka w L11 odtwarza tę samą zależność po uwzględnieniu seesaw. Portal reaguje inaczej. [240](iterations/iter-240-report.md) · [243](iterations/iter-243-report.md) · [247](iterations/iter-247-report.md) | To diagnostyka zapisanej siatki, przy stałej masie lekkiej i pozostałych założeniach L11. |

### Bieżące decyzje po iteracji 301

| Tor | 1 · Pytanie | 2 · Próba | 3 · Kontrola | 4 · Rozwidlenie | 5 · Co zapisujemy |
|---|---|---|---|---|---|
| N | Czy oba ustawienia mogą zachować te same obserwable przy dokładnie 255°? | Rozwiązanie wspólnej kinematyki z ruchomym kątem atmosferycznym, potem kontrola pełnego modelu. | Wspólna skala i ponowny rachunek widma, wybór rozdzielczości niezależny od tolerancji optymalizatora. | Po trafieniu mierzyć zapas i zakres. Po serii nieudanych startów raportować ich pokrycie. | Oddzielnie stan kinematyczny, zgodność z pełnym modelem i zgodność marginalna z danymi. [271](iterations/iter-271-report.md) · [299](iterations/iter-299-report.md) |
| Q | Czy istnieje mierzalny rozdzielnik po zachowaniu wspólnego sektora neutrin? | Test pełnej osiągalności wewnętrznej skali widma kwarków. | Algebraicznie oddzielić wielkości zależne od już dopasowanych oraz sprawdzić, czy porównywane skale mają tę samą normalizację. | Punkt wspólnej skali osłabia ten rozdzielnik. Różne lokalne ekstrema nakazują dalszą kontrolę przedziałową. | Osobno niezależna prognoza, wielkość zależna i parametr wewnętrzny bez zewnętrznego dopasowania. [297](iterations/iter-297-report.md) · [300](iterations/iter-300-report.md) |
| F | Czy skończona skala odcięcia i masa lekka mogą kompensować się przy tej samej masie ciężkiej? | Rozwiązać warunek F1/F2 po ustaleniu masy ciężkiej i pozwolić zmieniać się masie lekkiej. | Użyć solve'a z krokiem rozcinanym na progach i powtórzyć obliczenie po zmianie rozdzielczości. | Jeżeli rozwiązania się nakładają, sprawdzić pozostałe sprzężenia. Jeśli nie, odróżnić próbki od gwarancji dla całego przedziału. | Konwencję końca, typ minimum, parametry i błąd numeryczny przechowywać osobno. [298](iterations/iter-298-report.md) · [301](iterations/iter-301-report.md) |

### Decyzje po iteracji 377

| Tor | 1 · Pytanie | 2 · Próba | 3 · Kontrola | 4 · Rozwidlenie | 5 · Co zapisujemy |
|---|---|---|---|---|---|
| N | Kiedy różnica (emu) rzeczywiście znika? | Rozdzielić oryginalną teksturę, wyłączenie alternatywnych znaków oraz rozszerzenie z niezerową masą lekką. | Dla rozszerzenia wymagać tego samego widma i (m_{etaeta}), a dla oryginalnego modelu pełnych ograniczeń i fazy. | Udokumentować kontrprzykład albo dodatnią dolną granicę. Nie przenosić wyniku na inny zakres faz lub mas bez sprawdzenia. | Obserwabla, zakres i zależności między jej reprezentacjami. [Tożsamość](iterations/iter-363-report.md) · [Deformacja](iterations/iter-369-report.md) · [Granica](iterations/iter-377-report.md) |
| Q | Który operator może współistnieć z tym samym stanem neutrin? | Użyć filtra warunków koniecznych przed optymalizacją i porównać zgodne oraz przeciwne orientacje CP. | Odtworzyć znane punkty kontrolne z fizycznych parametrów i wyraźnie zapisać zakładane gałęzie projektora. | Operator przechodzący filtr nie jest rozwiązaniem. Dopiero bezpośrednio zweryfikowany punkt wchodzi do próby wspólnego CKM. | Katalog, objęte przedziały, warunki wykluczenia i nierozstrzygnięte obszary. [Katalog](iterations/iter-366-report.md) · [Filtr](iterations/iter-370-report.md) |
| F | Czy skala odcięcia jest jednoznaczna po zadaniu mas i portalu? | Rozdzielić przebieg samej skali odcięcia od przebiegu portalu przy zmianie progu skalarnego. | Powtórzyć całkowanie przy innym kroku i kontrolować zmianę znaku pochodnej przez osobne dopasowanie. | Jeśli jedna krzywa ma zwrot, nie wnioskować o wielokrotności rozwiązania z portalu bez sprawdzenia drugiej krzywej. | Punkty zwrotne z przedziałami, zakres prób i stan dowodu jednoznaczności. [Pochodne](iterations/iter-359-report.md) · [Punkt zwrotny](iterations/iter-368-report.md) |

## Jak wracają pozostałe tropy z mapy SEED

| Tropy | Kto podejmuje decyzję | Co uruchamia konkretny test |
|---|---|---|
| T01–T09 · odwrotności, bieguny, potęgi, logarytmy, hierarchie | Q wraz z koordynatorem | Mechanizm określa skalę, dziedzinę i wielkość przewidywaną poza dopasowaniem. W przypadku dwóch pierwiastków sprawdzamy oba przed odrzuceniem jednego. |
| T10–T14 · macierze odwrotne, wyznaczniki, rozgałęzienia, fazy i widma | N i Q | Jawny operator wiąże widmo i mieszanie albo nowa granica zmienia zbiór dopuszczalny. Do Q trafia dowód algebraiczny, do N zmieniona lista rozwiązań. |
| T15–T21 · tekstury, symetrie, partnerzy wektorowi, aksjon | Q, N i F | Konkretna tekstura daje inną obserwablę albo określony model pozwala obliczyć poprawkę pętlową do silnego CP. F sprawdza, czy dane o niej posłużyły do wyboru modelu. |
| T22–T28 · przepływ ze skalą, progi, krytyczność, topologia, kosmologia | F | Model określa widmo, schemat i warunek brzegowy. Przy porównaniu F1/F2 próg wyznaczony z jednej obserwabli musi zostać sprawdzony przy pomocy osobnej. |
| T29–T31 · stałe, geometria, regresja symboliczna i rekonstrukcja przepływu | Koordynator i właściciel odpowiedniego sektora | Dostępna jest bezwymiarowa wielkość kontrolna, zamknięta gramatyka i zbiór testowy. Liczba permutacji i dopuszczonych funkcji wchodzi do kosztu poszukiwania. |
| T32–T36 · RL, równowaga gałęzi, przedziały, spójność i niezależność | Wszystkie trzy zespoły | Zmiana algorytmu wymaga jednakowego budżetu porównania. Zmiana twierdzenia fizycznego wymaga osobnego sprawdzenia zakresu i danych. |

Pełne definicje tropów i wcześniejsze wyniki zawiera [mapa badań](research-map.md).
