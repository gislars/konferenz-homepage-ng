# 0001: Entscheidungen als ADRs festhalten

- **Status:** angenommen, ergänzt durch [0035](0035-regeln-fuer-entscheidungen.md) (Status, Änderungen, offene Punkte)
- **Datum:** 2026-12-18

## Kontext

Die bisherigen Entscheidungen standen verstreut in einer Übergabedatei für Agenten (nicht im Repository), in der LIESMICH und in `OFFENE-FRAGEN.md`. Für Menschen im Orgateam war nicht sichtbar, warum etwas so gebaut ist, und offene Entscheidungen gingen leicht unter.

## Möglichkeiten

1. **Weiter wie bisher** in Übergabedatei und LIESMICH: kein Aufwand, aber Begründungen fehlen oder sind nur für Agenten sichtbar.
2. **Ein Framework für spec-driven development** (z. B. OpenSpec): Vorschlag, Aufgabenliste und Spezifikation pro Änderung. Passt zu Projekten, in denen laufend Code entsteht; hier ist die meiste Arbeit Inhaltspflege, und die Regeln setzt bereits `make pruefen` durch. Zusätzliche Werkzeuge (Node) und doppelte Angaben neben LIESMICH und Prüfung.
3. **Architecture Decision Records:** pro Entscheidung eine kurze Markdown-Datei, ohne Werkzeug, für alle lesbar.

## Entscheidung

Möglichkeit 3. Entscheidungen stehen in `doku/entscheidungen/`, eine Datei je Entscheidung nach `0000-vorlage.md`, Übersicht in `README.md`.

## Folgen

- Die Anleitung für die tägliche Pflege bleibt `LIESMICH.md`; die ADRs liefern den Hintergrund.
- Neue Entscheidungen bekommen eine neue Datei; angenommene werden nicht umgeschrieben, sondern abgelöst.
- Offene Fragen an die Orga bleiben in `OFFENE-FRAGEN.md`; offene technische Entscheidungen werden ADRs mit Status „vorgeschlagen“.
