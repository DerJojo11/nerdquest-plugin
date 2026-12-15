#!/bin/sh
# Gibt die Grundregeln aus, wenn das Repo ein nerdquest-Projekt ist.
# Ohne design/projekt.json: nur ein Hinweis, dass der Skill projekt-einrichten hilft – oder nichts,
# wenn das Repo gar nicht danach aussieht (kein Git).
wurzel=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
# In der Cloud gibt der Projekt-Hook .claude/hooks/nerdquest-cloud.sh die Regeln aus.
if [ "${CLAUDE_CODE_REMOTE:-}" = "true" ] && [ -f "$wurzel/.claude/hooks/nerdquest-cloud.sh" ]; then
  exit 0
fi
if [ -f "$wurzel/design/projekt.json" ]; then
  cat "${CLAUDE_PLUGIN_ROOT}/regeln/grundregeln.md"
fi
exit 0
