# Minecraft AI Builder

Projekt narzędzia, które zamienia opis budynku na plan możliwy do zweryfikowania i zbudowania w Minecraft Java Edition.

## Kierunek MVP

- Małe domy o ograniczonych wymiarach i palecie bloków.
- Model językowy tworzy wersjonowany blueprint architektoniczny; zaufany, deterministyczny kod waliduje go i rozwija do bloków.
- Pierwszy pionowy wycinek działa poza grą i eksportuje strukturę do podglądu/testu. Integracja Fabric jest kolejnym etapem.
- Budowanie w świecie wymaga podglądu, potwierdzenia, limitów i możliwości przerwania.
- Bez trenowania własnego modelu w MVP.

## Dokumentacja

**Decyzje w `docs/decisions/` są źródłem aktualnych ustaleń.** Wszystkie są obecnie propozycjami do zatwierdzenia podczas implementacji.

- [Podejścia do generowania](docs/approaches.md) — porównanie reguł, szablonów i modeli.
- [Zakres MVP i blueprint](docs/decisions/04-blueprint-and-scope.md)
- [Platforma i wersja](docs/decisions/01-platform-and-version.md)
- [Architektura i integracja](docs/decisions/02-mod-architecture.md)
- [Umieszczanie bloków i cofanie](docs/decisions/03-incremental-building.md)
- [Walidacja, ewaluacja, dane i koszty](docs/decisions/05-validation-data-and-cost.md)
- [Krótki plan pierwszego wycinka](docs/next-steps.md)

Materiały pomocnicze: [testowanie](docs/testing-and-evaluation.md), [integracja z grą](docs/game-integration.md), [zbieranie danych](docs/data-collection.md), [koszt i wykonalność treningu](docs/training-cost-and-feasibility.md).

## Następny rezultat

Zbudować mały dom z ręcznie przygotowanego blueprintu, sprawdzić walidator i wygenerować plik struktury do inspekcji. Szczegóły i kryteria ukończenia: [docs/next-steps.md](docs/next-steps.md).
