# Testowanie i ewaluacja

Założenia benchmarku i metryki opisuje [decyzja 05](decisions/05-validation-data-and-cost.md). Ten dokument jest krótką checklistą warstw testowania.

## Warstwy

1. **Kod deterministyczny:** współrzędne, obroty, dachy, otwory, palette i limity; użyj ręcznych blueprintów jako fixture.
2. **Walidator:** poprawne i celowo błędne blueprinty; sprawdź, że naprawy nie osłabiają ograniczeń użytkownika.
3. **Eksport/import:** round-trip, orientacja, stany bloków i zachowanie granic struktury.
4. **Integracja w grze:** w świecie testowym sprawdź limity, uprawnienia, batchowanie, anulowanie, undo i częściowe błędy.
5. **Jakość:** stały benchmark promptów, automatyczna kontrola hard constraints i osobna ludzka ocena spójności oraz zgodności stylu.

Przed włączeniem placementu w świecie współdzielonym wymagaj poprawnego podglądu, walidacji wszystkich ograniczeń oraz widocznego i odzyskiwalnego stanu błędu.
