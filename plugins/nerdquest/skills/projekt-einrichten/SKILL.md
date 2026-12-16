---
name: projekt-einrichten
description: Richtet ein Repo nach dem nerdquest-Aufbau ein – Monorepo mit Hub in design/ (Steckbrief, Design-System, Features, Beschlüsse), Ticket- und PR-Vorlage, Plugin in .claude/settings.json, Labels und Meilenstein S-01 auf GitHub, Design System in Claude. Für neue Projekte und um bestehende Projekte nachzuziehen. Laden bei „richte das Projekt ein“, „neues Projekt“, „übernimm den nerdquest-Aufbau“ oder wenn design/projekt.json fehlt.
---

# Projekt einrichten (nerdquest:projekt-einrichten)

Ziel: Das Repo hat danach den Aufbau aus `vorlage/`, GitHub hat Labels und den ersten Sprint, in Claude gibt es das Design System. **Nichts Vorhandenes wird überschrieben.**

## 1. Fragen (einmal, gesammelt)
Frag nur, was du nicht aus dem Repo ablesen kannst:
- Name und ein Satz, worum es geht
- Plattformen: `app` (iOS + Android, ein Design), `web`, anderes
- Module = Code-Ordner (z. B. `ios`, `android`, `web`); bei einem bestehenden Repo aus den Ordnern ablesen und bestätigen lassen
- Arbeitszweig: Branch, von dem Features abzweigen und gegen den PRs laufen. Standard `main`; arbeitet das Repo mit `develop` als Staging, dann `develop`
- Design-System: Gibt es schon Farben, Schrift, Logo (Code, Figma, Bilder)? Wenn nein: Stimmung in drei Worten und eine Akzentfarbe

## 2. Dateien anlegen
```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/projekt_anlegen.py" . --name "<Name>" --repo <owner>/<repo> \
  --beschreibung "<ein Satz>" --plattformen app,web --module ios,android,web [--arbeitszweig develop]
```
Das Skript meldet Dateien, die schon da waren. Die gleichst du **von Hand** an (z. B. eine vorhandene `CLAUDE.md`: Projektbesonderheiten behalten, gemeinsame Regeln streichen, weil sie aus dem Plugin kommen).

## 3. Design-System festlegen
- Vorhandenes Design (Code, Assets) übernehmen: echte Werte aus dem Code in `design/design-system/tokens.json` eintragen, nichts schätzen.
- Sonst aus der Stimmung ein kleines System: Grund, Flächen, Text, **eine** Akzentfarbe, Erfolg, Fehler – je hell und dunkel. Schrift Inter, wenn nichts anderes passt.
- Kontrast prüfen, bis alles „ok“ ist:
  ```bash
  python3 "${CLAUDE_PLUGIN_ROOT}/scripts/kontrast.py" design/design-system/tokens.json
  ```
- `"status": "vorläufig …"` aus `tokens.json` entfernen, CHANGELOG-Eintrag anpassen.

## 4. Design System in Claude
Nur wenn die Artifact-Werkzeuge da sind (sonst überspringen und am Ende sagen):
1. `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/ds_aus_tokens.py" . <scratch-ordner> --neu`
2. Artifact aus dem Typ „Design System“ anlegen (Titel = Projektname), dann die erzeugten Dateien mit `publish_files` (mode `patch`) hochladen, `design-system.json` zuletzt.
3. Link in `design/projekt.json` → `designSystem` eintragen.
Später nach jeder Änderung an `tokens.json`: Schritt 1 ohne `--neu`, Dateien hochladen, `design-system.json` vorher lesen und nur `lastChange` ändern.

## 5. GitHub
```bash
sh "${CLAUDE_PLUGIN_ROOT}/scripts/einrichten.sh" <owner>/<repo> <module …>
```
Legt Labels und Meilenstein `S-01` an; Vorhandenes bleibt.

## 6. Abschluss
- Commit „nerdquest-Aufbau eingerichtet“, auf einem Branch mit PR – direkt auf `main` nur, wenn ich es sage (z. B. bei einem neuen, leeren Repo).
- Kurz berichten: was angelegt, was übersprungen (schon da), was offen (z. B. Design System nicht erzeugt).
- Vorschlagen, das erste Feature anzulegen: `design/features/_vorlage/feature.md` kopieren, dann Skill `nerdquest:design`.

## Ein bestehendes Projekt nachziehen
Gleiche Schritte. Besonders:
- Den Abschnitt „Sicherheitsnetz“ der `CLAUDE.md` aus der Vorlage übernehmen. Einen alten Projekt-Hook `.claude/hooks/nerdquest-cloud.sh` samt `SessionStart`-Eintrag entfernen: Cloud-Threads bekommen das Plugin über das Setup-Skript der Cloud-Umgebung.
- Alte Ordner (z. B. ein früherer Hub) nicht löschen; in `design/` übernehmen und mich fragen, ob der alte Ort weg kann.
- Tickets aus einem anderen System: erst fragen, dann als Issues anlegen, alte ID als Zeile im Text.
