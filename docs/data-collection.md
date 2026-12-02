# Dane do generowania i ewaluacji

Plan danych dla MVP znajduje się w [decyzji 05](decisions/05-validation-data-and-cost.md). Najpierw zbieraj materiał do benchmarku i testów; nie buduj dużego zbioru treningowego przed wykazaniem konkretnej potrzeby.

## Minimalne metadane struktury

- pochodzenie, autor i licencja/warunki użycia;
- wersja gry, format źródłowy, narzędzie konwersji i ostrzeżenia;
- wymiary, orientacja, paleta, stany bloków oraz typowe cechy architektoniczne;
- prompt i oczekiwane twarde ograniczenia, jeśli struktura jest przykładem benchmarkowym.

Zachowuj oryginały oddzielnie od znormalizowanych kopii. Wykrywaj duplikaty, sprawdzaj próbki wizualnie i dziel zbiór według źródła lub rodziny budynków, by podobne przykłady nie przeciekały między treningiem a testem. Publiczny dostęp do pliku nie oznacza prawa do redystrybucji ani trenowania.
