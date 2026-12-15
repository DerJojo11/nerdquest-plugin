#!/bin/sh
# Gibt die Grundregeln aus, wenn das Repo ein nerdquest-Projekt ist.
# Ohne design/projekt.json: nur ein Hinweis, dass der Skill projekt-einrichten hilft – oder nichts,
# wenn das Repo gar nicht danach aussieht (kein Git).
wurzel=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
if [ -f "$wurzel/design/projekt.json" ]; then
  cat "${CLAUDE_PLUGIN_ROOT}/regeln/grundregeln.md"
fi
exit 0
