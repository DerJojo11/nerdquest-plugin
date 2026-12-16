# nerdquest – Grundregeln (vom Plugin, gelten in diesem Projekt)

- Deutsch, kurz, direkt, du. Code-Kommentare deutsch, Bezeichner englisch.
- **Projekt-Steckbrief:** `design/projekt.json` (Name, Plattformen, Produktversion). Projektbesonderheiten: `CLAUDE.md` im Repo.
- **Tickets** sind GitHub Issues, Sprint = Meilenstein. Vor Arbeit an einem Issue den Skill `nerdquest:ticket` laden.
- **Design** (alles unter `design/`, jeder Canvas, jeder Design-Kommentar): vorher den Skill `nerdquest:design` laden.
- **Design-System:** Quelle ist `design/design-system/tokens.json`. Keine Farben, Abstände oder Schriftgrößen in Code oder Design, die dort nicht stehen. Änderungen daran nur mit meiner Freigabe und Eintrag im CHANGELOG.
- **Nie selbst mergen**, nie direkt auf `main` oder den Arbeitszweig pushen (`arbeitszweig` in `design/projekt.json`, sonst `main`), außer ich sage es ausdrücklich.
- Architektur, Auth, Zahlungen, Datenbankregeln: erst einen kurzen Plan im Issue, dann bauen.
- Beschlüsse als Zeile in `design/knowledge/beschluesse.md` (Datum, Beschluss, Grund).
