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

Nicht bereit: nicht anfangen, im Issue kommentieren, was fehlt.

## Umsetzen („Mach #12“)
1. Issue lesen, Bereitschaft prüfen.
2. Label `status:in-arbeit` setzen.
3. Branch `feature/<nr>-<kurzname>` bzw. `fix/<nr>-<kurzname>` von `main`.
4. Bei Architektur, Auth, Zahlungen, Datenbankregeln: erst kurzen Plan als Kommentar ins Issue.
5. Umsetzen, Tests und Build des Moduls laufen lassen.
6. PR gegen `main` mit der PR-Vorlage, erste Zeile `Fixes #<nr>`. Label `status:in-arbeit` → `status:review`.
7. **Nie selbst mergen.**

## Sprint
- Neuer Sprint = neuer Meilenstein `S-nn` mit Fälligkeitsdatum und einem Satz Ziel in der Beschreibung.
- Offene Issues am Sprint-Ende: in den nächsten Meilenstein schieben, nicht schließen.

## GitHub-API
Labels, Meilensteine, Issues und Kommentare gehen über REST (`gh api repos/<owner>/<repo>/…`). GitHub Projects (Board-Ansicht) ist nur zum Anschauen; nicht per API steuern.
