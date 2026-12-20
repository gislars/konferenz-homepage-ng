# 0005: Eine Datei pro Sponsor mit vorausgefüllten Feldern

- **Status:** angenommen, ergänzt durch [0059](0059-sponsorenreihenfolge-je-stufe.md)
- **Datum:** vor 2026-12-18, nachgetragen am 2026-12-18

## Kontext

Sponsoren standen zunächst gesammelt in `data/sponsoren.yaml`, Profiltexte getrennt davon. Wer einen Sponsor pflegte, musste mehrere Dateien kennen; leere Angaben wurden gelöscht, und beim nächsten Mal war unklar, was man eintragen kann.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung, siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

- **Pro Sache genau eine Datei:** jeder Sponsor, Medienpartner und Veranstalter ist `content/sponsor/<name>.md`, alle Angaben im Front Matter, darunter der Beschreibungstext. `data/sponsoren.yaml` gibt es nicht mehr.
- **Felder sind vorausgefüllt** (Wert `""`, mit Kommentar). Neue Dateien entstehen mit `make sponsor NAME=…` aus `archetypes/sponsor.md`.
- Leere oder gelöschte Felder sind erlaubt und erscheinen nicht auf der Website.

## Folgen

- Doppelte Felder brechen den Hugo-Bau ab; `make pruefen` nennt dann beide Zeilen in Klartext.
- Das gleiche Muster gilt für künftige Inhalte: lieber eine Datei je Eintrag mit allen Feldern als eine Sammeldatei.
