# Komponenten

Jede Komponente nutzt nur Tokens aus `tokens.json`. Varianten und Zustände sind fest; Neues nur mit Eintrag im CHANGELOG. Abweichungen je Plattform als Zeile „App:“ / „Web:“.

## Knopf
- **Varianten:** `primaer` (Fläche `akzent`, Text `auf-akzent`), `sekundaer` (Fläche `flaeche-2`, Text `text`), `text` (nur Text `akzent`)
- **Zustände:** normal, gedrückt, deaktiviert, lädt
- Höhe 48, Ecken `m`, Schrift `text` mit Gewicht 600, innen `l`
- Web: zusätzlich Zustand „Hover“ (Fläche 8 % dunkler)

## Eingabefeld
- **Teile:** Label (`label`), Feld (Höhe 48, Fläche `flaeche`, Linie `linie`), Hinweis/Fehler (`text-klein`)
- **Zustände:** leer, gefüllt, Fokus (Linie `akzent`, 2 px), Fehler (Linie und Text `fehler`)

## Plakette
- Schrift `label`, Ecken `rund`, innen `xs`/`s`
- **Varianten:** `neutral` (`flaeche-2`/`text-2`), `akzent` (`akzent-weich`/`akzent`), `erfolg` (`erfolg`/`auf-akzent`)
