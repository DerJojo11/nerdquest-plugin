#!/usr/bin/env python3
"""Legt den nerdquest-Aufbau in einem Repo an (Vorlage aus skills/projekt-einrichten/vorlage).

Vorhandene Dateien werden NIE überschrieben, nur gemeldet. Mehrfach aufrufbar.

  python3 projekt_anlegen.py <repo-ordner> --name "Beispiel-App" --repo example-owner/example-app \
      --beschreibung "Kurze Beschreibung in einem Satz" --plattformen app,web --module ios,android,web [--arbeitszweig develop]
"""
import argparse, datetime, json, pathlib, shutil, sys

VORLAGE = pathlib.Path(__file__).resolve().parent.parent / "skills" / "projekt-einrichten" / "vorlage"


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("ziel")
    a.add_argument("--name", required=True)
    a.add_argument("--repo", required=True, help="owner/name")
    a.add_argument("--beschreibung", default="")
    a.add_argument("--plattformen", default="app,web")
    a.add_argument("--module", default="")
    a.add_argument("--arbeitszweig", default="main", help="Branch, von dem Features abzweigen und gegen den PRs laufen")
    x = a.parse_args()

    ziel = pathlib.Path(x.ziel).resolve()
    if not (ziel / ".git").exists():
        print(f"Kein Git-Repo: {ziel}", file=sys.stderr)
        return 1
    module = [m for m in x.module.split(",") if m]
    werte = {
        "{{NAME}}": x.name,
        "{{REPO}}": x.repo,
        "{{BESCHREIBUNG}}": x.beschreibung or "Beschreibung folgt.",
        "{{DATUM}}": datetime.date.today().isoformat(),
        "{{PLATTFORMEN}}": json.dumps([p for p in x.plattformen.split(",") if p]),
        "{{MODULE}}": json.dumps({m: f"{m}/" for m in module}),
        "{{ARBEITSZWEIG}}": x.arbeitszweig,
        "{{MODUL_OPTIONEN}}": ", ".join((module or ["app"]) + ["design", "sonstiges"]),
    }
    neu, da = [], []
    for quelle in sorted(VORLAGE.rglob("*")):
        if quelle.is_dir():
            continue
        rel = quelle.relative_to(VORLAGE)
        dest = ziel / rel
        if dest.exists():
            da.append(str(rel))
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        text = quelle.read_text(encoding="utf-8")
        for k, v in werte.items():
            text = text.replace(k, v)
        dest.write_text(text, encoding="utf-8")
        neu.append(str(rel))
    print("Angelegt:", *neu, sep="\n  ") if neu else print("Nichts neu angelegt.")
    if da:
        print("Schon da, nicht angefasst (von Hand angleichen):", *da, sep="\n  ")
    return 0


if __name__ == "__main__":
    sys.exit(main())
