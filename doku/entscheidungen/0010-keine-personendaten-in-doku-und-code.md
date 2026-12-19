# 0010: Keine persönlichen Daten in Doku und Code

- **Status:** angenommen
- **Datum:** vor 2026-12-18, nachgetragen am 2026-12-18

## Kontext

Das Repository ist öffentlich. Namen von Vortragenden, Team und Sponsoren gehören auf die Website, sollen aber nicht in Anleitungen, Beispielen oder Skripten auftauchen, wo sie niemand mehr pflegt oder löscht.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung, siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

- Persönliche Daten nur in den Inhalten der Website (`content/`, `data/`).
- Nie in `LIESMICH.md`, `Makefile`, `werkzeug/`, `layouts/`, `hugo.toml`, Workflows, Kommentaren, Beispielen und diesen Entscheidungen.
- Beispiele nur mit Platzhaltern: „Vorname Nachname“, „Beispiel GmbH“, `info@beispiel.de`, `+49 30 123456`, pretalx-Code `ABCDEF`.
- Skripte schreiben nur neutrale Angaben ins Repository.

## Folgen

`make pruefen` meldet E-Mail-Adressen und Telefonnummern in Doku und Code als Fehler (Ausnahmen: Platzhalter und Adressen unter `fossgis.de`).
