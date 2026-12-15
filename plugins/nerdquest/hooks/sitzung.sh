#!/bin/sh
# Gibt die Grundregeln aus, wenn ein nerdquest-Projekt da ist (design/projekt.json).
# Gesucht wird im Git-Root des Startordners, sonst eine Ebene tiefer:
# Cloud-Threads starten im Ordner über den ausgecheckten Repos.
regeln="${CLAUDE_PLUGIN_ROOT}/regeln/grundregeln.md"
wurzel=$(git rev-parse --show-toplevel 2>/dev/null) || wurzel=""
if [ -n "$wurzel" ] && [ -f "$wurzel/design/projekt.json" ]; then
  cat "$regeln"
  exit 0
fi
projekte=""
for f in ./*/design/projekt.json; do
  [ -f "$f" ] && projekte="$projekte ${f%/design/projekt.json}"
done
if [ -n "$projekte" ]; then
  cat "$regeln"
  echo
  echo "nerdquest-Projekte unter dem Startordner:$projekte"
fi
exit 0
