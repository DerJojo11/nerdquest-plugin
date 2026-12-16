---
name: design
description: Regeln für Design-Arbeit in einem nerdquest-Projekt – Design-System aus design/design-system/tokens.json, ein Canvas je Feature in Claude mit einer Seite je Produktversion und einer Reihe je Plattform, Kommentare auf der laufenden Seite einarbeiten, Release sperrt die Seite; neue Features kreativ in drei Varianten, Apple- und Material-Richtlinien, Prüfliste vor der Abnahme. Laden vor jeder Arbeit unter design/, an einem Design-Canvas oder Design System in Claude und bei jedem Design-Kommentar.
---

# Design (nerdquest:design)

## Wo was liegt

| Was | Wo | Quelle? |
|---|---|---|
| Projekt-Steckbrief | `design/projekt.json` | ja: Plattformen, Produktversion, Links zu Design System und Canvases |
| Design-System | `design/design-system/tokens.json` | **ja** |
| Komponenten | `design/design-system/komponenten.md` | ja |
| Design System in Claude | Artifact, Link in `projekt.json` | nein, Abbild von `tokens.json` |
| Screens eines Features | Design-Canvas in Claude, Link in `projekt.json` und `feature.md` | ja, für das Aussehen |
| Stand eines Features | `design/features/<feature>/feature.md` | ja: Plattformen, Seiten, Änderungsprotokoll, Abnahme |

## Versionen: Design-Version = Produktversion

- `projekt.json` → `produktversion` ist die Version, an der gerade gearbeitet wird (z. B. `1.0`). App und Web erscheinen gemeinsam unter dieser Version.
- **Ein Canvas je Feature, eine Seite je Produktversion.** Seiten-ID `v1-0`, Name `1.0 · in Arbeit` bzw. `1.0 · live`.
- **Kommentare werden auf der laufenden Seite eingearbeitet.** Keine neue Seite pro Kommentar oder Runde. Beim Veröffentlichen ein kurzes Label setzen und eine Zeile ins Änderungsprotokoll der Version in `feature.md` (Datum, Änderung, Anlass).
- **Release:** Alle Artboards der Seite `locked: true`, Seite in `<version> · live` umbenennen, Stand in `feature.md` auf `live`. Die nächste Produktversion beginnt mit einer Kopie der Seite (`1.1 · in Arbeit`), Dateien mit Suffix der Version (`Liste-1-1.dc.html`), Links darin anpassen. Ein Feature, das sich in einer Version nicht ändert, bekommt keine neue Seite.
- Ältere Stände: Seite der früheren Version im Canvas, Git-Tag des Releases (friert auch `design/` ein), Zwischenstände in der Versionsgeschichte des Canvas.

## Plattformen

- Plattform-Regeln (Apple, Material, Web): `richtlinien.md` in diesem Skill-Ordner lesen, bevor ein Screen entsteht.

- Plattformen stehen in `projekt.json` → `plattformen`, z. B. `["app", "web"]`. **„app“ heißt iOS und Android mit demselben Design.** Einen eigenen Screen für `ios` oder `android` nur, wo sich die Plattform wirklich anders verhält (Navigation, Teilen, Systemdialoge) – dann im Dateinamen vermerken (`Teilen-ios.dc.html`).
- **Auf jeder Seite eine Reihe je Plattform**, gleiche Screens untereinander:
  - Reihe „App“: 390 × 844, y = 0
  - Reihe „Web“: 1440 breit (`expand: "fill"`, fluide), darunter mit 120 px Abstand; wenn sinnvoll zusätzlich eine mobile Web-Breite
  - je Reihe eine Notiz `kind: "title1"` mit dem Plattformnamen über der Reihe
- Dunkelmodus: mindestens ein Screen je Plattform zusätzlich dunkel, am Ende der Reihe.

## Design-System

- Nur Tokens aus `tokens.json`. Werte im Canvas als Hex aus `tokens.json` (hell bzw. dunkel), nie geschätzt.
- Fehlt ein Token oder eine Komponente: **nicht improvisieren.** Vorschlag im Kommentar oder Issue, Änderung erst nach meiner Freigabe: `tokens.json` ändern, Version anheben, Eintrag in `CHANGELOG.md`, Kontrast prüfen (`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/kontrast.py design/design-system/tokens.json`), dann das Design System in Claude abgleichen (`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/ds_aus_tokens.py …`, siehe Skill `projekt-einrichten`, Schritt 4).
- Komponenten in `komponenten.md`: Abschnitt je Komponente mit Varianten, Zuständen, Tokens; Abweichungen je Plattform als eigene Zeile „App:“ / „Web:“.

## Canvas bauen (Artifact-Typ „Design“)

- Design System installieren (wie es die Typ-Anleitung sagt), Link aus `projekt.json`.
- Sprache `lang="de"`, echte `<button>`, `<a href>`, `<input>` mit `<label>`, Ziele ≥ 44 px, Text ≥ 4,5:1, keine Emojis, keine gefakten Statusleisten.
- Screens untereinander verlinken (`<a href="Liste.dc.html">`), `is_interactive: true`, damit man sie im Abspielmodus durchklicken kann.
- Neuer Canvas: Link in `projekt.json` → `canvas.<feature>` und in `feature.md`.

## Neues Feature: kreativ entwerfen

Bei einem neuen Feature oder Screen nicht die erste naheliegende Lösung bauen, sondern **drei Varianten** nebeneinander auf der laufenden Seite (eigene Spalte je Variante, Notiz darüber):
1. **Nah am Bestand** – nutzt vorhandene Muster der App, kleinster Schritt.
2. **Mutiger** – gleiche Aufgabe, stärkere Hierarchie, eine auffällige Idee (z. B. großes Bild, ungewöhnliche Anordnung, Bewegung als Hinweis).
3. **Anderer Ablauf** – die Aufgabe anders lösen (weniger Schritte, andere Reihenfolge, Geste statt Knopf).

Je Variante eine Zeile: Idee, was sie besser macht, was sie kostet.

Kreativ heißt hier: Aufbau, Hierarchie, Ablauf, Bewegung, Mikro-Interaktionen, leere Zustände, Illustration und Texte. **Keine Standard-Optik:** jede Variante hat eine klare Richtung, statt alles gleich wichtig zu machen. Die Tokens bleiben fest; braucht eine Idee eine neue Farbe oder Komponente, als Vorschlag markieren (siehe Design-System).

Ich wähle oder mische. Danach nur noch die gewählte Variante weiterführen, die anderen vom Board nehmen (bleiben in der Versionsgeschichte).

Bei Änderungen an einem bestehenden Screen oder bei Kommentaren keine Varianten, außer ich frage danach.

## Prüfliste vor der Abnahme

Erst wenn alles erfüllt ist, das Design zur Abnahme vorlegen; was nicht erfüllt ist, mit Grund nennen.
- [ ] Nur Tokens aus `tokens.json` und Komponenten aus `komponenten.md`; Neues als Vorschlag markiert
- [ ] Kontrast: `kontrast.py` meldet für die verwendeten Paare „ok“ (Text 4,5:1, große Schrift und Symbole 3:1)
- [ ] Trefferflächen ≥ 44 pt (Android 48 dp)
- [ ] Hell und dunkel; große Schrift bricht das Layout nicht
- [ ] Zustände: leer, laden, Fehler, ohne Netz
- [ ] Plattform-Verhalten nach `richtlinien.md` (Zurück, Systemleisten, Teilen, sichere Ränder)
- [ ] Bewegung sparsam und mit „Bewegung reduzieren“ abschaltbar
- [ ] Zerstörerische Aktionen rot und mit Bestätigung oder Rückgängig
- [ ] Screens verlinkt und im Abspielmodus durchklickbar

## Kommentare

1. `read_comments` lesen, die Stelle (Anker) und den Wunsch verstehen.
2. Auf der laufenden Seite umsetzen. Ist der Wunsch eine Geschmacksfrage mit mehreren Wegen, einen wählen und im Kommentar sagen, welchen.
3. Im Kommentar kurz antworten: was geändert, wo. Rückfrage, wenn etwas offen ist.
4. Zeile ins Änderungsprotokoll von `feature.md`, Commit.
5. Thread nur schließen, wenn alles erledigt und nichts zu entscheiden ist.

## Abnahme

Ich nehme ab. Dann: Stand in `feature.md` auf `abgenommen`, Label `design:abgenommen` an alle Issues des Features, im Issue die Zeile `Design: <feature>@<version>` ausfüllen.
