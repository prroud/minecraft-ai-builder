# Platforma, świat i wykonanie

Szczegółowe ustalenia platformy, wykonania i bezpieczeństwa są w [decyzji 01](decisions/01-platform-and-version.md), [decyzji 02](decisions/02-mod-architecture.md) i [decyzji 03](decisions/03-incremental-building.md). Ten plik zbiera ich operacyjne konsekwencje.

## Kontrakt wykonania

- Cel docelowy MVP: Java Edition i Fabric w jednej przypiętej wersji.
- Pierwszy prototyp: niezależny generator eksportujący strukturę; bez edycji prawdziwego świata.
- Integracja gry: serwer jest autorytetem dla zmian, a użytkownik ogląda podgląd i potwierdza budowę.
- Limity obejmują wymiary, wysokość, liczbę bloków, dozwolone bloki i rozmiar partii.
- Zajęte bloki nie są po cichu niszczone. Zmiana istniejących bloków wymaga jawnego trybu i cofania.
- Długie zadania mają postęp, pauzę/anulowanie i czytelny stan błędu.

Survivalowy bot, zbieranie zasobów, adaptacja do terenu i obsługa wielu platform pozostają poza pierwszym zakresem.
