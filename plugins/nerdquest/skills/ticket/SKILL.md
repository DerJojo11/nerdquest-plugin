---
name: ticket
description: Regeln für Tickets in einem nerdquest-Projekt – GitHub Issues mit Vorlage, Labels und Meilenstein als Sprint; wann ein Issue bereit ist, Branch- und PR-Regeln, Labels mitführen. Laden vor dem Anlegen, Planen oder Umsetzen eines Issues („Mach #12“) und vor jedem PR.
---

# Tickets (nerdquest:ticket)

## Issue anlegen
- Vorlage „Ticket“: **Ziel**, **Akzeptanzkriterien** (je Kriterium eine Checkbox, prüfbar), **Design** (`<feature>@<version>` oder leer), **Modul**, **Hinweise**.
- Labels: genau ein `typ:*`, die betroffenen `modul:*`, ein `prio:*`; `design`, wenn es an einem Design hängt.
- Meilenstein: der laufende Sprint (`S-nn`), sonst ohne.
- Ein Issue = eine prüfbare Sache. Größeres in mehrere Issues teilen.

## Bereit?
Ein Issue ist bereit, wenn
1. Akzeptanzkriterien da sind,
2. kein Label `status:blockiert`,
3. bei Label `design` auch `design:abgenommen` gesetzt ist.

Nicht bereit: nicht anfangen, im Issue kommentieren, was fehlt. Fehlt nur die Design-Abnahme, zusätzlich die Abnahme vorlegen (nächster Abschnitt).

## Design-Abnahme vorlegen
Wenn ein Issue nur an der fehlenden Design-Abnahme hängt, nicht einfach stoppen, sondern mir die Abnahme vorlegen:
1. Feature und Version bestimmen: Zeile `Design:` im Issue, sonst `produktversion` in `design/projekt.json` und das passende Feature unter `design/features/`.
2. Link zum Canvas mit der Seite der Version nennen (aus `feature.md`, z. B. `…#page-v1-0`) und den Stand aus `feature.md`.
3. Offene Kommentar-Threads im Canvas auflisten, je einer Zeile mit Screen und Frage. Wenn ich sie nicht lesen kann, sagen, dass ich die Kommentare im Canvas prüfen soll.
4. Fragen: „Nimmst du `<feature>@<version>` ab, oder soll ich erst etwas ändern?“
5. Antwort „abgenommen“: Abnahme nach dem Skill `nerdquest:design` durchführen (Stand in `feature.md`, Label `design:abgenommen` an alle Issues des Features, Zeile `Design:` im Issue), dann mit dem Issue weitermachen.
   Antwort mit Änderungswünschen: Änderungen nach `nerdquest:design` einarbeiten und erneut vorlegen. Das Issue bleibt bis zur Abnahme liegen.
6. Ohne ausdrückliche Abnahme von mir nie `design:abgenommen` setzen, auch nicht, wenn keine Kommentare offen sind.

## Umsetzen („Mach #12“)
1. Issue lesen, Bereitschaft prüfen. Fehlt nur die Design-Abnahme: vorlegen (siehe oben), sonst stoppen.
2. Label `status:in-arbeit` setzen.
3. Branch `feature/<nr>-<kurzname>` bzw. `fix/<nr>-<kurzname>` vom Arbeitszweig: `arbeitszweig` aus `design/projekt.json`, fehlt das Feld, `main`.
4. Bei Architektur, Auth, Zahlungen, Datenbankregeln: erst kurzen Plan als Kommentar ins Issue.
5. Umsetzen, Tests und Build des Moduls laufen lassen.
6. PR gegen den Arbeitszweig mit der PR-Vorlage, erste Zeile `Fixes #<nr>`. Label `status:in-arbeit` → `status:review`.
   Ist der Arbeitszweig nicht `main`, schließt GitHub das Issue erst, wenn der Arbeitszweig nach `main` gemergt wird (Release). Bis dahin bleibt es offen mit `status:review`.
7. **Nie selbst mergen.**

## Sprint
- Neuer Sprint = neuer Meilenstein `S-nn` mit Fälligkeitsdatum und einem Satz Ziel in der Beschreibung.
- Offene Issues am Sprint-Ende: in den nächsten Meilenstein schieben, nicht schließen.

## GitHub-API
Labels, Meilensteine, Issues und Kommentare gehen über REST (`gh api repos/<owner>/<repo>/…`). GitHub Projects (Board-Ansicht) ist nur zum Anschauen; nicht per API steuern.
