# 0042: make als Bedienung, Python und Chromium für die Werkzeuge

- **Status:** angenommen
- **Datum:** vor 2026-12-19, nachgetragen am 2026-12-19
- **Entschieden von:** Orgateam

## Kontext

Das Orgateam soll Vorschau, Prüfung, neue Sponsoren, Fahrplan und Bau ohne Kenntnis der einzelnen Werkzeuge bedienen können. Die Prüfungen ([0009](0009-regeln-als-pruefung.md)) messen auch Handy-Ansicht, Kontrast und Tippziele; das geht nur in einem echten Browser.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung). Erkennbare Alternativen: Node-basierte Werkzeuge (wie bei OpenSpec in [0001](0001-entscheidungen-als-adr.md) verworfen), oder nur Hugo ohne eigene Werkzeuge.

## Entscheidung

- **`make`** ist die einzige Bedienoberfläche: `make` zeigt alle Befehle mit Erklärung.
- Eigene Werkzeuge in `werkzeug/` sind **Python 3** mit wenigen Paketen (PyYAML, Pillow).
- Handy-, Kontrast- und Tippzielmessung nutzen ein installiertes **Chromium oder Chrome**. Fehlt es, entfallen nur diese Prüfungen, mit Hinweis (`python3 werkzeug/pruefen.py --schnell` lässt sie bewusst weg).

## Folgen

- Benötigt: `make`, `hugo` (Version aus `.hugo-version`, [0011](0011-feste-hugo-version.md)), `python3` mit PyYAML und Pillow, für die vollständige Prüfung Chromium.
- Neue Werkzeuge werden als `make`-Ziel mit `##`-Erklärung angelegt.
- Nachteil: Unter Windows ohne WSL fehlt `make` meist; dort hilft nur die Prüfung auf GitHub.
