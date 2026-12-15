#!/bin/sh
# Cloud-Sitzungen (Claude-Projekt-Threads) haben das nerdquest-Plugin nicht installiert.
# Dieser Hook holt es als Dateien und gibt Grundregeln und Skill-Pfade aus.
# Auf dem Mac ist das Plugin installiert, dort tut der Hook nichts.
[ "$CLAUDE_CODE_REMOTE" = "true" ] || exit 0
grep -q '"nerdquest@nerdquest"' "$HOME/.claude/plugins/installed_plugins.json" 2>/dev/null && exit 0

ziel="$HOME/.nerdquest-plugin"
if [ ! -d "$ziel/.git" ]; then
  if ! git clone -q --depth 1 https://github.com/DerJojo11/nerdquest-plugin "$ziel" >/dev/null 2>&1; then
    echo "Hinweis: Das nerdquest-Plugin war nicht erreichbar. Es gelten die Regeln aus CLAUDE.md."
    exit 0
  fi
fi
p="$ziel/plugins/nerdquest"
cat "$p/regeln/grundregeln.md"
cat <<TEXT

## nerdquest-Skills in dieser Cloud-Sitzung
Das Plugin ist hier nicht als Plugin geladen. Seine Skills liegen als Dateien vor. **Lies die passende Datei vollständig, bevor du loslegst**, und folge ihr wie einem Skill:
- Tickets, „Mach #<nr>“, Branches, PRs: \`$p/skills/ticket/SKILL.md\`
- Alles unter design/, Canvas, Design System, Design-Kommentare: \`$p/skills/design/SKILL.md\`
- Projekt einrichten oder nachziehen: \`$p/skills/projekt-einrichten/SKILL.md\`
\`\${CLAUDE_PLUGIN_ROOT}\` in diesen Dateien steht für \`$p\`.
TEXT
exit 0
