# 0003: Ein Ordner pro Jahrgang

- **Status:** angenommen
- **Datum:** vor 2026-12-18, nachgetragen am 2026-12-18

## Kontext

Jede Konferenz hat eigene Texte, Sponsoren und Termine. Die Seiten früherer Jahre sollen unverändert erreichbar bleiben (`fossgis-konferenz.de/<jahr>/`).

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung, siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

Jeder Jahrgang ist ein eigenes, vollständiges Hugo-Projekt in einem Ordner, der nur die Jahreszahl trägt: `2027/`, später `2028/`. Der neue Jahrgang entsteht als Kopie des vorigen; ältere Jahrgänge werden danach nicht mehr geändert.

## Folgen

- Ablauf beim Jahreswechsel: `doku/betrieb.md`, „Neuer Jahrgang“.
- Verbesserungen an Vorlagen und Werkzeugen gelten nur für den Jahrgang, in dem sie gemacht werden.
- GitHub prüft und baut immer den neuesten Jahrgangsordner.
