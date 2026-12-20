# 0053: Tage der Konferenzwoche mit Datum und Art statt Reihenfolge und Ja/Nein

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0016](0016-konferenzdaten-ohne-darstellung.md) (Konferenzdaten ohne Darstellung)

## Kontext

[0016](0016-konferenzdaten-ohne-darstellung.md) hält fest, dass die Liste `woche` in `data/konferenz.yaml` noch an der Reihenfolge hängt: kein Datum je Tag, ein freier Tag in der Mitte ist nicht ausdrückbar, und `haupt: true/false` sagt nur Ja oder Nein statt der Art des Tages. Das sollte mit dem Redesign geändert werden, damit die Daten nur einmal umgebaut werden.

## Möglichkeiten

1. **So lassen:** keine Arbeit, aber Wochentage und Lücken müssen aus der Reihenfolge erraten werden.
2. **Datum und Art je Tag:** jeder Tag nennt sein Datum und seine Art (Konferenz, Workshops, Community); Wochentag und Haupttage werden berechnet.

## Entscheidung

Möglichkeit 2. Jeder Eintrag in `woche` hat `datum` und `art` (`konferenz`, `workshops`, `community`). Lücken zwischen den Tagen sind erlaubt. `haupt` entfällt.

## Folgen

- Wochentage, Haupttage und Texte wie „Mittwoch bis Freitag“ berechnet `layouts/partials/konferenz.html`.
- `make pruefen` prüft Datum und Art (Schema `werkzeug/konferenz.schema.json`).
- Offen aus 0016 bleibt das Zwei-Spalten-Modell der Tickets (`vor_ort` / `online`); Leistungen je Ticket sind verworfen (`doku/redesign.md`).
