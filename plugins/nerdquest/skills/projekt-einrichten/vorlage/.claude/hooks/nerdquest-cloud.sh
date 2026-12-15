#!/bin/sh
# Cloud-Sitzungen (Claude-Projekt-Threads) haben das nerdquest-Plugin nicht sicher geladen:
# Ist es nicht installiert, fehlt es; wird es beim Start erst installiert, wirkt es erst nach einem Neustart.
# Darum holt dieser Hook das Plugin in der Cloud immer als Dateien und gibt Grundregeln und Skill-Pfade aus.
# Auf dem Mac (lokal) ist das Plugin installiert, dort tut der Hook nichts.
# Was er getan hat, steht in /tmp/nerdquest-hook.log.
log=/tmp/nerdquest-hook.log
echo "$(date '+%F %T') remote=${CLAUDE_CODE_REMOTE:-} home=$HOME pwd=$(pwd)" >>"$log" 2>/dev/null
if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  echo "  lokal, nichts zu tun" >>"$log" 2>/dev/null
  exit 0
fi

ziel="$HOME/.nerdquest-plugin"
if [ -d "$ziel/.git" ]; then
  git -C "$ziel" pull -q --ff-only >>"$log" 2>&1 || true
elif ! git clone -q --depth 1 https://github.com/DerJojo11/nerdquest-plugin "$ziel" >>"$log" 2>&1; then
  echo "  Klonen fehlgeschlagen" >>"$log" 2>/dev/null
  echo "Hinweis: Das nerdquest-Plugin war nicht erreichbar (Details in $log). Es gelten die Regeln aus CLAUDE.md."
  exit 0
fi
p="$ziel/plugins/nerdquest"
echo "  Plugin bereit: $p" >>"$log" 2>/dev/null
cat "$p/regeln/grundregeln.md"
cat <<TEXT

## nerdquest-Skills in dieser Cloud-Sitzung
Die Skills liegen als Dateien vor. Steht \`nerdquest:ticket\` usw. nicht als Skill zur Verfügung, **lies die passende Datei vollständig, bevor du loslegst**, und folge ihr wie einem Skill:
- Tickets, „Mach #<nr>“, Branches, PRs: \`$p/skills/ticket/SKILL.md\`
- Alles unter design/, Canvas, Design System, Design-Kommentare: \`$p/skills/design/SKILL.md\`
- Projekt einrichten oder nachziehen: \`$p/skills/projekt-einrichten/SKILL.md\`
\`\${CLAUDE_PLUGIN_ROOT}\` in diesen Dateien steht für \`$p\`.
TEXT
exit 0
