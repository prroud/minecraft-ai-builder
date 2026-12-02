# Koszt i wykonalność treningu

Decyzję o kosztach MVP opisuje [decyzja 05](decisions/05-validation-data-and-cost.md). Ten dokument podsumowuje, dlaczego trening nie jest częścią pierwszego wydania.

## MVP bez treningu

Użyj istniejącego modelu do utworzenia kompaktowego blueprintu, a geometrię generuj deterministycznym kodem. Koszt inferencji zależy od wybranego dostawcy, modelu, długości promptu, odpowiedzi i liczby prób; sprawdź aktualny cennik dopiero przy wyborze dostawcy i przygotowaniu budżetu.

Trening wymaga stabilnej reprezentacji, danych z prawami użycia, normalizacji struktur, etykiet, podziału bez duplikatów, eksperymentów i ewaluacji. Dla generacji voxelowej dochodzą problemy reprezentacji rzadkiej geometrii i jakości przestrzennej.

## Bramka decyzyjna

Najpierw zmierz baseline i pogrupuj błędy. Fine-tuning rozważaj przy powtarzalnych błędach interpretacji, których przykłady mogą nauczyć. Błędy geometrii naprawiaj w kompilatorze; ograniczoną różnorodność rozwiązuj najpierw komponentami lub retrieval. Voxelowe generowanie ma sens dopiero po wykazaniu konkretnej luki przestrzennej i dostępności wiarygodnych danych.
