#!/usr/bin/env python3
"""Erzeugt aus design/design-system/tokens.json die Dateien für das Design System in Claude
(Artifact-Typ „Design System“): project/tokens.json (Format des Typs), project/tokens.css,
project/README.md, project/components/Cover/preview.html und – mit --neu – project/design-system.json.

  python3 ds_aus_tokens.py <repo-ordner> <ausgabe-ordner> [--neu]

Danach die Dateien mit publish_files auf das Artifact laden (mode "patch"). Bei einem bestehenden
System: design-system.json NICHT neu schreiben, sondern vorher lesen und nur lastChange setzen
(siehe Anleitung des Typs).
"""
import argparse, datetime, json, pathlib, subprocess

NUTZUNG = {
    "grund": "Seitenhintergrund jedes Screens.",
    "flaeche": "Karten, Eingabefelder, Blätter über dem Grund.",
    "flaeche-2": "Sekundär-Knopf, abgesetzte Bereiche, leere Bildflächen.",
    "linie": "Trennlinien und Rahmen von Eingabefeldern.",
    "text": "Haupttext und Titel auf grund, flaeche und flaeche-2.",
    "text-2": "Nebentext: Preise, Hinweise, Metadaten.",
    "akzent": "Primär-Knopf, Links, Fokusrahmen. Sparsam: eine Hauptaktion pro Screen.",
    "auf-akzent": "Text und Symbole auf akzent.",
    "akzent-weich": "Hervorgehobene Flächen, Plakette „akzent“; Text darauf in akzent.",
    "erfolg": "Bestätigungen, Plakette „erfolg“.",
    "fehler": "Fehlermeldungen und Fehlerrahmen.",
    "titel-gross": "Screen-Titel, einmal oben pro Screen.",
    "titel": "Abschnittstitel, Titel in Karten.",
    "text-klein": "Hinweise unter Feldern, Nebeninfos.",
    "label": "Feld-Labels und Plaketten.",
}


def main() -> None:
    a = argparse.ArgumentParser()
    a.add_argument("repo")
    a.add_argument("aus")
    a.add_argument("--neu", action="store_true")
    x = a.parse_args()
    repo = pathlib.Path(x.repo).resolve()
    aus = pathlib.Path(x.aus) / "project"
    (aus / "components" / "Cover").mkdir(parents=True, exist_ok=True)
    src = json.loads((repo / "design/design-system/tokens.json").read_text(encoding="utf-8"))
    pj = json.loads((repo / "design/projekt.json").read_text(encoding="utf-8"))
    komp = (repo / "design/design-system/komponenten.md").read_text(encoding="utf-8")
    sha = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "--short", "HEAD"]).decode().strip()
    name = pj["name"]
    jetzt = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    h, d = src["farben"]["hell"], src["farben"]["dunkel"]
    farben = [{"name": k, "value": {"light": h[k].lower(), "dark": d.get(k, h[k]).lower()},
               "usage": NUTZUNG.get(k, "Siehe komponenten.md.")} for k in h]
    stile = [{"name": k, "fontSize": f"{v['groesse']}px", "lineHeight": f"{v['zeilenhoehe']}px",
              "fontWeight": v["gewicht"], "usage": NUTZUNG.get(k, "")}
             for k, v in src["schrift"].items() if k != "familie"]
    familie = src["schrift"].get("familie", "Inter")
    stack = f'"{familie}", system-ui, -apple-system, sans-serif'
    tok = {
        "name": name, "version": 1,
        "color": {"themes": [{"id": "light", "name": "Hell"}, {"id": "dark", "name": "Dunkel"}], "tokens": farben},
        "type": {"fonts": [], "families": {"sans": stack}, "groups": [{"name": "Text", "family": "sans", "styles": stile}]},
        "spacing": {"tokens": [{"name": f"abstand-{k}", "value": f"{v}px", "usage": f"Abstand {k}."} for k, v in src["abstand"].items()]},
        "radius": {"tokens": [{"name": f"ecke-{k}", "value": f"{v}px", "usage": f"Ecke {k}."} for k, v in src["ecken"].items()]},
        "shadow": {"tokens": [{"name": f"schatten-{k}", "value": v, "usage": f"Schatten {k}."} for k, v in src.get("schatten", {}).items()]},
        "meta": {"source": "github", "repo": pj["repo"], "ref": f"main@{sha}",
                 "paths": {"tokens": ["design/design-system/tokens.json"], "docs": ["design/design-system/komponenten.md"]},
                 "synced": jetzt[:10]},
    }
    (aus / "tokens.json").write_text(json.dumps(tok, ensure_ascii=False, indent=1), encoding="utf-8")

    css = [f"/* {name} — generated from tokens.json */", ':root, [data-theme="light"] {']
    css += [f"  --{c['name']}: {c['value']['light']};" for c in farben]
    css += [f"  --{t['name']}: {t['value']};" for t in tok["shadow"]["tokens"]]
    css += ["}", '[data-theme="dark"] {'] + [f"  --{c['name']}: {c['value']['dark']};" for c in farben] + ["}", ":root {"]
    css += [f"  --{t['name']}: {t['value']};" for t in tok["spacing"]["tokens"] + tok["radius"]["tokens"]]
    css += [f"  --font-sans: {stack};", "}"]
    css += [f".{s['name']} {{ font-family: var(--font-sans); font-size: {s['fontSize']}; line-height: {s['lineHeight']}; font-weight: {s['fontWeight']}; }}" for s in stile]
    (aus / "tokens.css").write_text("\n".join(css) + "\n", encoding="utf-8")

    (aus / "README.md").write_text(f"""# {name}

{pj.get('beschreibung', '')}

> **Quelle:** `design/design-system/tokens.json` im Repo {pj['repo']} (Stand `{sha}`). Dieses Design System ist ein Abbild davon. Änderungen zuerst dort, mit Eintrag in `design/design-system/CHANGELOG.md`, dann hier neu abgleichen.

## Grundsätze
- Eine Hauptaktion pro Screen in `akzent`, alles andere `sekundaer` oder `text`.
- Karten heben sich mit `flaeche` und Schatten vom `grund` ab; `linie` nur für Felder und Trenner.
- Hell und dunkel sind gleichwertig; Text auf `akzent` ist immer `auf-akzent`.
- Schrift {familie}: `titel-gross` einmal oben pro Screen, `titel` für Abschnitte, `text` für alles Lesbare, `text-klein` für Nebeninfos, `label` für Labels und Plaketten.
- Plattformen: {', '.join(pj.get('plattformen', []))}. „app“ heißt iOS und Android mit demselben Design.

{komp.replace('# Komponenten', '## Komponenten', 1)}
""", encoding="utf-8")

    zeile = pj.get("beschreibung") or "Design-System"
    (aus / "components/Cover/preview.html").write_text(f"""<!-- @dsCard height=288 -->
<div class="cover">
<!-- Blöcke: akzent, text, akzent-weich, erfolg, flaeche-2 als ungleiche Streifen, 112 hoch (3,5 × abstand-xxl)
     Anordnung: Band oben über die volle Breite, Name darunter
     Muster: Pillen mit ecke-rund – weiche Ecken sind das Erkennungszeichen von Plaketten und Karten
     Raster: Pillen 48×24 im Abstand abstand-l, Scheiben r=abstand-l -->
<svg class="band" viewBox="0 0 960 112" width="960" height="112" aria-hidden="true">
  <rect class="b1" x="0" y="0" width="400" height="112"/><rect class="b2" x="400" y="0" width="160" height="112"/>
  <rect class="b3" x="560" y="0" width="160" height="112"/><rect class="b4" x="720" y="0" width="80" height="112"/>
  <rect class="b5" x="800" y="0" width="160" height="112"/>
  <g class="p1"><rect x="32" y="24" width="48" height="24" rx="12"/><rect x="96" y="24" width="48" height="24" rx="12"/><rect x="160" y="24" width="48" height="24" rx="12"/><rect x="64" y="64" width="48" height="24" rx="12"/><rect x="128" y="64" width="48" height="24" rx="12"/></g>
  <g class="p2"><rect x="584" y="24" width="48" height="24" rx="12"/><rect x="648" y="24" width="48" height="24" rx="12"/><rect x="616" y="64" width="48" height="24" rx="12"/></g>
  <g class="p3"><circle cx="448" cy="56" r="16"/><circle cx="512" cy="56" r="16"/><circle cx="848" cy="40" r="16"/><circle cx="912" cy="72" r="16"/></g>
</svg>
<div class="text"><div class="name">{name}</div><div class="zeile">{zeile}</div></div>
</div>
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap');
body{{margin:0;background:var(--grund)}}
.cover{{width:960px;height:288px;background:var(--grund);position:relative;overflow:hidden}}
.band{{display:block}}
.b1{{fill:var(--akzent)}}.b2{{fill:var(--text)}}.b3{{fill:var(--akzent-weich)}}.b4{{fill:var(--erfolg)}}.b5{{fill:var(--flaeche-2)}}
.p1{{fill:var(--akzent-weich)}}.p2{{fill:var(--akzent)}}.p3{{fill:var(--grund)}}
.text{{position:absolute;left:48px;top:144px;max-width:640px}}
.name{{font-family:var(--font-sans);font-weight:700;font-size:64px;line-height:.95;color:var(--text);letter-spacing:-0.02em}}
.zeile{{font-family:var(--font-sans);font-size:14px;line-height:20px;color:var(--text-2);margin-top:16px}}
</style>
""", encoding="utf-8")

    if x.neu:
        idx = {"v": 3, "layout": "files", "createdOnFiles": {"v": 1, "at": jetzt}, "title": name, "namespace": name.replace(" ", ""),
               "libraries": [], "sections": {}, "groups": [], "assetGroups": {}, "blobs": {},
               "docs": {"readme": "project/README.md", "sections": []},
               "lastChange": {"by": "Claude", "at": jetzt, "via": f"GitHub · {pj['repo']}@{sha}", "note": "Aus design/design-system/tokens.json erzeugt"}}
        (aus / "design-system.json").write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(str(p) for p in sorted(aus.rglob("*")) if p.is_file()))


if __name__ == "__main__":
    main()
