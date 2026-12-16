# Plattform-Richtlinien (Kurzfassung)

Eigene Zusammenfassung der Regeln, die in nerdquest-Projekten wirklich vorkommen. Im Zweifel gilt das Original:
- Apple Human Interface Guidelines: https://developer.apple.com/design/human-interface-guidelines
- Material Design 3: https://m3.material.io

## Für alle Plattformen
- Trefferfläche: iOS mindestens 44 × 44 pt, Android mindestens 48 × 48 dp, Web mindestens 44 × 44 px. Kleine Symbole bekommen unsichtbares Polster.
- Text mindestens 4,5:1 Kontrast, große Schrift und Symbole 3:1.
- Farbe nie als einziges Signal (Fehler auch mit Text oder Symbol).
- Große Schrift muss gehen: Layout wächst mit, nichts wird abgeschnitten.
- Bewegung abschaltbar: „Bewegung reduzieren“ (iOS) bzw. „Animationen entfernen“ (Android), `prefers-reduced-motion` (Web) → Überblenden statt Fliegen.
- Jede Ansicht hat Zustände für leer, laden, Fehler, ohne Netz.
- Zerstörerische Aktionen (Löschen, Abmelden): rot, mit Bestätigung oder Rückgängig.

## iOS (Apple HIG)
- Navigation: großer Titel oben, der beim Scrollen zur kompakten Leiste wird; Zurück per Wisch vom linken Rand – nie blockieren.
- Tab-Leiste für die Hauptbereiche (3–5), immer sichtbar auf oberster Ebene.
- Sheets für Nebenaufgaben, mit Griff oben; Abbrechen links, Bestätigen rechts.
- Systemschrift SF Pro mit Dynamic Type; Textstile statt fester Größen.
- Sichere Ränder (Notch, Home-Leiste) frei halten.
- Haptik sparsam: Erfolg, Auswahl, Warnung – nicht bei jedem Tipp.
- Kontextmenü per langem Drücken, Wischaktionen in Listen.

## Android (Material 3)
- Zurück: System-Geste und Zurück-Taste müssen immer funktionieren; vorausschauendes Zurück (Predictive Back) nicht verhindern.
- Navigation unten (Navigation Bar) für 3–5 Bereiche; App-Leiste oben.
- Teilen, Datei wählen, Rechte abfragen: System-Dialoge verwenden, nicht nachbauen.
- Systemleisten (Status- und Navigationsleiste) randlos mitdenken (Edge-to-Edge), Inhalte nicht darunter verstecken.
- Schrift skaliert mit der Systemeinstellung (sp).

## Ein Design für iOS und Android („app“)
- Das **Aussehen** folgt dem Design-System (oft iOS-nah), das **Verhalten** folgt der Plattform: Zurück, Systemleisten, Teilen, Rechte, Benachrichtigungen.
- Wo das Verhalten sich wirklich unterscheidet, eigener Screen mit Suffix (`Teilen-android.dc.html`).

## Web
- Alles per Tastatur erreichbar, sichtbarer Fokus.
- Hover nur als Zusatz, nie als einziger Weg zu einer Funktion.
- Fluide Breiten; mobile Breite ab 375 px mitprüfen.
