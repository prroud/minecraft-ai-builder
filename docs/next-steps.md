# Plan pierwszego pionowego wycinka

## Cel

Przejść od blueprintu do sprawdzalnej struktury domu bez zależności od modelu ani działającego serwera. Ten etap zweryfikuje kontrakt danych i geometrię przed budową interfejsu Fabric.

## Kolejność

1. **Ustalić kontrakt blueprintu** — wersja schematu, wymiary, piętra, paleta, otwory, typ dachu i orientacja. Zacząć od jednego przykładowego domu.
2. **Napisać walidator** — odrzucać nieznane bloki, wymiary poza limitami, współrzędne poza bryłą i niekompletne wymagane elementy.
3. **Zaimplementować geometrię deterministyczną** — fundament, podłogi, ściany, drzwi, okna i jeden typ dachu. Wynik ma być powtarzalny dla tego samego blueprintu.
4. **Eksportować strukturę** — wybrać format zgodny z docelowym narzędziem i zachować stany bloków oraz orientację.
5. **Obejrzeć wynik w świecie testowym** — potwierdzić wymiary, wygląd i poprawność importu. Zapisać zrzut oraz znane problemy.
6. **Przygotować benchmark promptów** — mały, stały zestaw wymagań; na tym etapie oceniać ręczne blueprinty i kompilator. Integrację planera LLM dodać po ustabilizowaniu schematu.

## Kryteria ukończenia

- Jeden dom mieści się w jawnych limitach MVP i respektuje paletę.
- Błędne oraz przekraczające limity blueprinty są odrzucane z czytelnym powodem.
- Ten sam poprawny blueprint daje identyczny wynik.
- Wyeksportowana struktura otwiera się w docelowym narzędziu lub świecie testowym z poprawnymi blokami i orientacją.
- Zapisany jest co najmniej jeden przykład poprawny i jeden przypadek odrzucony jako regresja.

## Po tym etapie

Zamrozić pierwszą wersję schematu, dodać planner LLM za wymiennym interfejsem i porównać wyniki na benchmarku. Następnie podłączyć przepływ do moda Fabric: podgląd, potwierdzenie, etapowe stawianie i kontrola uprawnień.
