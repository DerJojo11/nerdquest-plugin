#!/usr/bin/env python3
"""Prüft die Textkontraste eines nerdquest-tokens.json (WCAG, mind. 4,5:1) für hell und dunkel.

  python3 kontrast.py design/design-system/tokens.json     → Exit 1, wenn ein Paar durchfällt
"""
import json, sys

PAARE = [  # (Text, Grund)
    ("text", "grund"), ("text", "flaeche"), ("text", "flaeche-2"),
    ("text-2", "grund"), ("text-2", "flaeche"), ("text-2", "flaeche-2"),
    ("akzent", "grund"), ("akzent", "flaeche"), ("akzent", "akzent-weich"),
    ("auf-akzent", "akzent"), ("fehler", "flaeche"), ("erfolg", "flaeche"),
]


def leucht(h: str) -> float:
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def verhaeltnis(a: str, b: str) -> float:
    x, y = sorted((leucht(a), leucht(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def main() -> int:
    farben = json.load(open(sys.argv[1], encoding="utf-8"))["farben"]
    schlecht = 0
    for theme, f in farben.items():
        for t, g in PAARE:
            if t not in f or g not in f:
                continue
            r = verhaeltnis(f[t], f[g])
            ok = r >= 4.5
            schlecht += not ok
            print(f"{'ok ' if ok else 'ZU WENIG'} {theme:7} {t:11} auf {g:13} {r:5.2f}:1")
    return 1 if schlecht else 0


if __name__ == "__main__":
    sys.exit(main())
