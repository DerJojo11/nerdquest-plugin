# nerdquest-plugin

Claude-Code-Plugin für die Arbeitsweise in allen nerdquest-Projekten:

- **Monorepo** pro Projekt, der **Hub** liegt im Ordner `design/` (Steckbrief `projekt.json`, Design-System, Features, Beschlüsse)
- **Tickets** als GitHub Issues, Sprint = Meilenstein
- **Design** im Design-Canvas von Claude: ein Canvas je Feature, eine Seite je Produktversion, eine Reihe je Plattform

## Inhalt

| Teil | Wofür |
|---|---|
| Hook beim Sitzungsstart | gibt in Projekten mit `design/projekt.json` die [Grundregeln](plugins/nerdquest/regeln/grundregeln.md) aus |
| Skill `projekt-einrichten` | neues Projekt anlegen oder ein bestehendes nachziehen |
| Skill `design` | Regeln für Design-System, Canvas, Versionen, Plattformen, Kommentare |
| Skill `ticket` | Regeln für Issues, Bereitschaft, Design-Abnahme vorlegen, Branches, PRs |
| `scripts/` | Vorlage kopieren, Labels/Meilenstein anlegen, Kontrast prüfen, Design System aus `tokens.json` erzeugen |

## Einbinden

In jedem Projekt liegt `.claude/settings.json` (legt der Skill `projekt-einrichten` an):

```json
{
  "extraKnownMarketplaces": {
    "nerdquest": { "source": { "source": "github", "repo": "DerJojo11/nerdquest-plugin" } }
  },
  "enabledPlugins": { "nerdquest@nerdquest": true }
}
```

Damit lädt jede Claude-Code-Sitzung im Repo das Plugin. Von Hand im Terminal:

```bash
claude plugin marketplace add DerJojo11/nerdquest-plugin
```
```bash
claude plugin install nerdquest@nerdquest
```

## Neues Projekt

1. Leeres Repo auf GitHub anlegen.
2. Plugin einbinden (oben), Sitzung im Repo starten.
3. „Richte das Projekt ein.“

## Regeln ändern

Hier im Repo ändern, Version in `plugins/nerdquest/.claude-plugin/plugin.json` anheben, pushen. Alle Projekte bekommen es beim nächsten Plugin-Update.

## Cloud-Threads (Claude-Projekte)
Projekt-Threads laufen in der Cloud, dort ist das Plugin nicht installiert. Jedes Projekt aus der Vorlage hat deshalb den Hook `.claude/hooks/nerdquest-cloud.sh`: Er holt dieses Repo beim Sitzungsstart als Dateien (dafür muss es öffentlich sein) und gibt Grundregeln und Skill-Pfade aus. Auf dem Mac, wo das Plugin installiert ist, tut er nichts. Fällt alles aus, greift das „Sicherheitsnetz“ in der `CLAUDE.md`.

### Setup-Skript der Cloud-Umgebung
Projekt-Threads starten, bevor das Repo ausgecheckt ist; der Projekt-Hook läuft dort nicht. Verlässlich ist das Setup-Skript der Cloud-Umgebung (läuft vor dem Start von Claude):
```bash
claude plugin marketplace add DerJojo11/nerdquest-plugin || true
claude plugin install nerdquest@nerdquest || true
```
