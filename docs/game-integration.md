# Integracja z Minecraft

Docelowa platforma i podział komponentów są opisane w [decyzji 01](decisions/01-platform-and-version.md) i [decyzji 02](decisions/02-mod-architecture.md). Plan pierwszego eksportu znajduje się w [next-steps.md](next-steps.md).

## Etap prototypu

Kompilator eksportuje strukturę do uzgodnionego formatu, którą można obejrzeć w świecie testowym. Należy sprawdzić wymiary, orientację, stany bloków i semantykę początku struktury. Format jest częścią granicy kompatybilności, więc jego wersję oraz narzędzie importu trzeba zapisać.

## Etap Fabric

Mod zbiera prompt, pokazuje podgląd i status zadania. Zmiany świata wykonuje strona serwerowa po autoryzacji; wywołania modelu nie mogą blokować ticków. Umieszczanie odbywa się w ograniczonych partiach z anulowaniem i opcjonalnym undo.

Klucze dostawcy nie mogą być osadzone w dystrybuowanym kliencie. Domyślnie wysyłaj tylko prompt i opcje potrzebne do planowania, bez zrzutów świata czy tożsamości gracza.
