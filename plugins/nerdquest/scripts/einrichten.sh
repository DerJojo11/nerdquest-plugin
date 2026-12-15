#!/bin/sh
# Legt Labels und den ersten Meilenstein S-01 in einem GitHub-Repo an. Mehrfach aufrufbar:
# vorhandene Labels und Meilensteine bleiben, wie sie sind.
#   sh einrichten.sh <owner/repo> [modul ...]     z. B. sh einrichten.sh example-owner/example-app ios android web
set -u
repo=${1:?owner/repo fehlt}; shift
R="repos/$repo"

label() { # name farbe beschreibung
  if gh api "$R/labels" -f name="$1" -f color="$2" -f description="$3" >/dev/null 2>&1; then
    echo "  + $1"
  else
    echo "  = $1 (schon da)"
  fi
}

echo "Labels in $repo:"
label "typ:feature" 1D76DB "Neue Funktion"
label "typ:bug" D73A4A "Fehler"
label "typ:design" C2410C "Design-Arbeit im Canvas"
label "typ:aufgabe" BFD4F2 "Sonstige Aufgabe"
for m in "$@"; do label "modul:$m" BFDADC "Modul $m"; done
label "prio:hoch" B60205 "Zuerst"
label "prio:mittel" FBCA04 "Normal"
label "prio:niedrig" C2E0C6 "Wenn Zeit ist"
label "design" F9D0C4 "Hängt an einem Design"
label "design:abgenommen" 0E8A16 "Design ist abgenommen, Umsetzung darf starten"
label "status:in-arbeit" 5319E7 "Wird gerade umgesetzt"
label "status:review" 0052CC "PR offen"
label "status:blockiert" 000000 "Wartet auf etwas"

if gh api "$R/milestones?state=all&per_page=100" --jq '.[].title' | grep -qx "S-01"; then
  echo "Meilenstein S-01 schon da"
else
  faellig=$(date -u -d "+14 days" +%Y-%m-%dT23:00:00Z 2>/dev/null || date -u -v+14d +%Y-%m-%dT23:00:00Z)
  gh api "$R/milestones" -f title="S-01" -f description="Erster Sprint" -f due_on="$faellig" >/dev/null && echo "Meilenstein S-01 angelegt (fällig $faellig)"
fi
