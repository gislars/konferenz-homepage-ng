# 0009: Regeln werden von make pruefen durchgesetzt

- **Status:** angenommen
- **Datum:** vor 2026-12-18, nachgetragen am 2026-12-18

## Kontext

Das Orgateam wechselt, und nicht alle kennen die Regeln für Dateinamen, Felder, Bilder, Schriftbild und Barrierefreiheit. Regeln, die nur in einer Anleitung stehen, werden vergessen.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung, siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

- Regeln werden möglichst als Prüfung in `werkzeug/pruefen.py` (`make pruefen`) geschrieben, nicht nur als Text.
- Meldungen sind Klartext und sagen, was zu tun ist; Stufen `FEHLER` (beheben), `WARNUNG` (sollte behoben werden), `HINWEIS` (zur Kontrolle).
- Dazu gehören: **einheitliches Schriftbild** (Farben nur über CSS-Variablen, Schriftgrößen nur aus der `--text-*`-Skala, Schnitt nur 400/700), **Barrierefreiheit** (Alternativtexte, Überschriften, Kontrast nach WCAG AA), **Handy-Ansicht** (320 und 375 px, Tippziele ab 24 px), Links, Bilder, Front Matter und doppelte Angaben.
- Dieselbe Prüfung läuft lokal und bei jedem Pull Request auf GitHub; gemergt wird nur, wenn sie grün ist.

## Folgen

Neue Regeln bekommen eine neue Prüfung mit verständlicher Meldung. Die Referenz (`2027/REFERENZ.md`) beschreibt, was geprüft wird; die Prüfung ist die verbindliche Fassung.
