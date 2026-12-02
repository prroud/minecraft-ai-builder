# Jakość i ryzyka

Metryki oraz decyzje o danych i kosztach opisuje [decyzja 05](decisions/05-validation-data-and-cost.md). Ten plik zbiera kryteria oceny jakości produktu.

## Oceniaj osobno

- **Zgodność:** wymiary, wymagane pomieszczenia, cechy i bloki.
- **Poprawność strukturalna:** elementy w granicach, połączone zgodnie z planem, bez oczywistych błędów.
- **Jakość wizualna:** proporcje, elewacja, dach i paleta oceniane przez ludzi.
- **Niezawodność:** preview, placement, anulowanie i odzyskiwanie po błędzie.

Nie łącz tych wymiarów w jedną ocenę „jakości”. Zachowuj reprezentatywne porażki jako przypadki regresji i porównuj warianty na tym samym benchmarku. Do treningu lub retrieval używaj tylko danych o znanym pochodzeniu i prawach użycia.
