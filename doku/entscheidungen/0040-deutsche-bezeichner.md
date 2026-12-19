# 0040: Deutsche Namen für Dateien, Felder und Befehle

- **Status:** angenommen
- **Datum:** vor 2026-12-19, nachgetragen am 2026-12-19
- **Entschieden von:** Orgateam

## Kontext

Die Website pflegt ein ehrenamtliches, deutschsprachiges Orgateam, das wechselt und oft keine Programmiererfahrung hat. Es arbeitet mit Ordnern, Front Matter, `data/konferenz.yaml` und `make`-Befehlen.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung). Erkennbare Alternative: englische Namen, wie in Hugo-Themes und Softwareprojekten üblich.

## Entscheidung

Alles, was das Orgateam liest oder eintippt, hat deutsche Namen ohne Umlaute: Ordner und Dateien (`werkzeug/`, `entscheidungen/`), Felder (`fristen`, `art: ermaessigt`, `aktiv`), `make`-Ziele (`vorschau`, `pruefen`, `bauen`), Prüfregeln und Meldungen. Feste Namen von Hugo und anderen Werkzeugen (`content/`, `layouts/`, `draft`, `weight`) bleiben englisch.

## Folgen

- Neue Felder, Shortcodes, Ziele und Prüfregeln werden deutsch benannt.
- Nachteil: Ein Mix aus deutschen und englischen Namen ist unvermeidlich; wer aus anderen Hugo-Projekten kommt, muss umdenken.
