# Przepływ i architektura

Zakres MVP określa [decyzja 04](decisions/04-blueprint-and-scope.md), a docelową integrację [decyzja 02](decisions/02-mod-architecture.md).

## Przepływ danych

1. Użytkownik podaje opis i ograniczenia: wymiary, styl, paletę oraz wymagane elementy.
2. Żądanie jest normalizowane; istotne konflikty wymagają doprecyzowania.
3. Planner zwraca wersjonowany blueprint, nie listę tysięcy bloków ani wykonywalny kod.
4. Walidator sprawdza schemat, limity, bloki i wymagania.
5. Deterministyczny kompilator tworzy uporządkowane rozmieszczenia bloków.
6. Użytkownik ogląda podgląd i zatwierdza zmianę świata.
7. Wykonawca umieszcza bloki partiami; zadanie raportuje postęp i błędy.

## Granice komponentów

- **Planner:** interpretuje intencję; może być modelem zewnętrznym, lokalnym albo atrapą testową.
- **Blueprint i walidator:** niezależne od dostawcy modelu i kodu świata, z twardymi limitami.
- **Kompilator:** zaufany kod odpowiedzialny za geometrię, stany bloków i kolejność.
- **Adapter świata:** eksport schematu w pierwszym wycinku, później serwerowa integracja Fabric.

Wywołania sieciowe nie mogą blokować ticków gry. Model, importowany blueprint i współrzędne należy traktować jako niezaufane dane. Nigdy nie wykonuj kodu wygenerowanego przez model.

## Sekwencja prac

Najpierw niezależny rdzeń i eksport struktury, potem planner LLM, a następnie in-game UI i serwerowa realizacja. Dzięki temu problemy geometrii można diagnozować bez uruchamiania moda.
