# Iteracja 220 · recenzja SEED i rozstrzygnięcie trzech przypadków pierwiastka

Status: complete

Przegląd obejmuje mapę 36 tropów, syntezę wyników F001–F008, rejestr prognoz, wcześniejsze porównanie polityk przeszukiwania oraz serię prac o mieszaniu kwarków i leptonów do iteracji 219. Obliczenia wykonane ponownie w tej recenzji dotyczą nierówności dla trzech klas, zachowanych rozwiązań i związku między kątami. Wnioski o pozostałych sektorach opierają się na zapisanych raportach projektu.

## Nowe ograniczenie w sektorze kwarków

W trzech klasach pozostawionych otwartymi w [218](iter-218-report.md) mniejszy rzeczywisty pierwiastek równania na t zawsze daje z poniżej wymaganego 0,13. Wynik dotyczy dodatniego odbicia, wszystkich czterech zestawów znaków kwarkowych i zakresu wejść z iteracji 198.

| Klasa operatora | Górna granica z dla mniejszego pierwiastka, zaokrąglona w górę |
|---|---:|
| (3, 9/2, 1/6) | 0,082294 |
| (3, 6, 1/6) | 0,123441 |
| (9/2, 9, 1/6) | 0,123441 |

W [210](iter-210-report.md) obliczono w narożnikach prostokąta CKM dwie współrzędne, p = sin²θ i x = sinθ cosθ sinφ. Obie zależą afinicznie od k² i od monotonicznie przekształconego ilorazu CKM. Wartości w czterech narożnikach dla każdego zestawu znaków obejmują więc wnętrze. Po zaokrągleniu na zewnątrz p mieści się w [0,038; 0,044], |x| < 0,023 oraz 0 < r_d < 0,052. Dla dodatniego odbicia otrzymujemy

$$H_{11}=r_d^2+p(1-r_d^2)\leq 0.046585024,\qquad
\operatorname{Re}H_{12}=(1-r_d^2)\sqrt{p(1-p)-x^2}>0.18869.$$

Współczynnik kwadratowy w równaniu z [206](iter-206-report.md) jest dodatni. Mniejszy rzeczywisty pierwiastek leży na lewo od wierzchołka lub w wierzchołku, więc

$$t_-\leq-\frac{c_y\operatorname{Re}H_{12}}{H_{11}}<0,\qquad
z_- = \frac{c_x-c_y}{t_-}\leq\frac{c_y-c_x}{c_y}\frac{H_{11}}{\operatorname{Re}H_{12}}.$$

We wszystkich trzech klasach zachodzi c_y > c_x. Wstawienie ograniczeń daje tabelę. W poprzednim rachunku dolną granicą Re H12 było zero, przez co z tych samych wejść uzyskano szerokie przedziały. Wartości liczbowe w obecnym rachunku pochodzą z narożników odtworzonych w podwójnej precyzji i zaokrąglonych z zapasem. Kontrola objęła 2048 ustalonych losowań i 16 punktów brzegowych na klasę i zestaw znaków, cztery rozwiązania z 211 oraz wszystkie 30 przechodzących rekordów użytych do kontroli z 209 i 216, łącznie z powtórzeniami.

Złożenie tej nierówności z [210](iter-210-report.md) i [212](iter-212-report.md) zostawia co najwyżej jeden pierwiastek na klasę i zestaw znaków w 27 klasach. Pozostałe dwie klasy odpadają na warunku stosunku mas. Z 896 kombinacji w oryginalnym katalogu wystarczy rozpatrywać najwyżej 216 (27 klas × 4 zestawy znaków × 2 ustawienia). Wśród ocalałych kombinacji trzeba nadal sprawdzać wszystkie warunki dopasowania. Punkt spełniający wyjściowe założenia z mniejszym pierwiastkiem i z ≥ 0,13 byłby bezpośrednim kontrprzykładem. Rozszerzenie zakresu CKM albo obniżenie progu z wymaga ponownego obliczenia granic.

## Co pokazują dane o neutrinach

W [219](iter-219-report.md) ustawienia 102 i 120 zbliżają się do tej samej zadanej trójki masy efektywnej, fazy CP i kąta atmosferycznego. Zapisane wartości sin²θ12 wynoszą odpowiednio 0,314710 i 0,311992, a sin²θ13 wynoszą 0,021908 i 0,023501. Są to różnice między dwoma konkretnymi rozwiązaniami. Ocena separacji całych ustawień wymaga objęcia ich dopuszczalnych obszarów.

Wszystkie trzy kąty już uczestniczyły w selekcji rozwiązań poprzez wspólny warunek zgodności. Dodatkowo przy ustalonej fazie i kącie atmosferycznym dokładny warunek E17, |Uτ1|²=1/6, nakłada jedno równanie na dwa pozostałe kąty. Podstawienie czterech obserwabli z obu rozwiązań 219 odtwarza 1/6 z odchyleniem poniżej 10⁻¹². Dalsza analiza obu kątów powinna profilować ich wspólną dozwoloną krzywą. Ślepa prognoza wymaga wyboru danych i warunków selekcji przed dopasowaniem. Próbę rozstrzygnięcia samego E17 definiuje istniejący [rejestr prognoz](../predictions.md).

## Recenzja pozostałych kierunków

| Kierunek | Co można wywnioskować z zapisanych wyników | Co może zmienić ocenę |
|---|---|---|
| Wzory, geometria, stałe | F005 wykazał kompresję dzięki powtarzalnym częściom wzorów, a F008 powiązał część wystąpień π z geometrią i normalizacją. F003 przetestował konkretną krótką gramatykę na stosunkach mas i nie znalazł trafienia. F001 wycofano po kontroli. | Dla hiperboli, permutacji i nowych gramatyk liczy się przewidywanie odłożonej wielkości bez dostrajania. [Rejestr wyników](../../findings/README.md) |
| FOUNDATION, progi i kosmologia | W obliczeniu projektu F1 wiąże masę topu z warunkiem na sprzężenie Higgsa przy założonym widmie między skalami. W podanym wariancie Modelu Standardowego F2 pozostawia niezerową resztę. Liczba 33 określa zakres spisu wejść po dodaniu kosmologii. | Pomiar masy topu w zdefiniowanym schemacie i niezależne ograniczenia na progi badają różne założenia. [FOUNDATION](../foundation.md) · [rejestr](../predictions.md) |
| Kwarki, symetrie i silne CP | E18 daje wąski przedział kąta α w literalnej teksturze. W rozszerzeniu z partnerem wektorowym rzeczywisty wyznacznik sprawdzono na poziomie drzewowym. Zakres stosowalności tych dwóch wyników jest różny. | Bezpośredni pomiar α według E18 oraz rachunek poprawek pętlowych w określonym modelu rozszerzonym. [Transport](iter-191-report.md) · [rozszerzenie](iter-199-report.md) |
| RL i przeszukiwanie | Na tej samej zredukowanej siatce iteracji 185 RL znalazł rzadkie ustawienie 120 w 5 z 12 uruchomień, a losowanie jednostajne w 1 z 12. Obecna nierówność ogranicza zbiór kombinacji dla obu metod. | Porównanie na ocalałych kombinacjach przy tym samym budżecie i niezależnych startach. [Porównanie](iter-185-report.md) |
| Pozostałe tropy z mapy | Warianty logarytmiczne, inne symetrie rodzinne, progi kosmologiczne i ograniczenia spójności mają osobne mechanizmy i warunki testu. Ta recenzja nie dostarczyła im nowych danych pomiarowych. | Zależnie od tropu potrzebna jest prognoza odłożonej wielkości, test zmiany skali lub kontrola kosztu przeszukiwania. [Mapa 36 tropów](../research-map.md) |

Podstawowy model CSD2 i jego osadzenia w teoriach unifikacji mają opublikowane źródło. Nowa nierówność powyżej dotyczy konkretnego rozszerzenia i zakresu użytego w tym repozytorium. [Antusch i współautorzy](https://arxiv.org/abs/1808.09364)

Reproduce with `python experiments/2026-12-11-iter220/vertex_bound.py`. [Full output](../../experiments/2026-12-11-iter220/output-vertex.json).
