# {{NAME}}

Die gemeinsamen Arbeitsregeln kommen aus dem Plugin **nerdquest** (Grundregeln beim Sitzungsstart, Skills `nerdquest:design`, `nerdquest:ticket`, `nerdquest:projekt-einrichten`). Hier steht nur, was für dieses Projekt besonders ist.

## Sicherheitsnetz, falls das Plugin fehlt
- Vor „Mach #<nr>“ prüfen, ob das Issue bereit ist: Akzeptanzkriterien da, kein `status:blockiert`, bei Label `design` auch `design:abgenommen`.
- Fehlt nur die Design-Abnahme: nicht anfangen, sondern mir die Abnahme vorlegen (Canvas-Link, offene Kommentare, Frage „Nimmst du ab?“). `design:abgenommen` setzt du nur nach meinem ausdrücklichen „abgenommen“.
- Branch `feature/<nr>-<kurzname>` vom Arbeitszweig (`arbeitszweig` in `design/projekt.json`), PR dorthin mit `Fixes #<nr>`, Labels `status:in-arbeit` → `status:review`, nie selbst mergen.

## Projekt
- Steckbrief: `design/projekt.json`
- {{BESCHREIBUNG}}

## Module
<!-- je Modul: Ordner, Sprache, wie bauen und testen -->

## Besonderheiten
<!-- z. B. Datenschutz, externe Dienste, Dinge, die Claude nicht anfassen soll -->
