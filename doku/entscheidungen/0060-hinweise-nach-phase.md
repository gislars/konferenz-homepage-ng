# 0060: Hinweise in der Seitenleiste auch nach Phase

- **Status:** angenommen
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0006](0006-zeitabhaengiges-im-browser.md)

## Kontext

Hinweise in `data/hinweise.yaml` erscheinen mit `ab`/`bis` zu festen Tagen. Ein Hinweis, der jedes Jahr wiederkommt (z. B. „Jetzt Ticket sichern“ während des Ticketverkaufs), braucht damit jedes Jahr neue Daten. Die Websites früherer Jahrgänge bleiben online; dort darf nach der Konferenz kein Hinweis mehr erscheinen, der zum Ticketkauf oder Ähnlichem auffordert.

## Möglichkeiten

1. **Nur `ab`/`bis`:** einfach, aber jedes Jahr neu einzutragen.
2. **`phase` zusätzlich zu `ab`/`bis`:** dieselben vier Phasen wie im Shortcode `phase` (`vor`, `shop`, `woche`, `nach`), berechnet aus den Daten des Jahrgangs.

## Entscheidung

Möglichkeit 2, unter zwei Bedingungen: Es darf nicht komplizierter werden, und es muss erkennbar sein, was gilt. Deshalb entweder `ab`/`bis` oder `phase`, nie beides (`make pruefen` meldet sonst einen Fehler). Ein Hinweis ohne `bis` und ohne `phase` endet mit `konferenz_ende`; vergisst man das Ende, bleibt er so nicht für immer auf der alten Website stehen. Soll er länger erscheinen, braucht er ein `bis` oder `phase: nach` (die letzte Phase endet nie). Die vier Phasen sind im Kopf von `data/hinweise.yaml` mit ihrer Bedeutung erklärt, und im Kasten „Test“ der Vorschau lassen sie sich ansehen.

## Folgen

- Code: `layouts/partials/hinweise.html` schreibt `data-phase` an den Hinweis und blendet ihn im Browser nach der Phase aus `kopf.html` aus. Beim Bau nach `konferenz_ende` fehlen Hinweise ohne `nach` ganz im HTML; eine frühere Phase kann nicht wiederkommen. Alte Jahrgänge zeigen also auch ohne neuen Bau und ohne JavaScript keine überholten Hinweise.
- Nebenbei behoben: Ein `link` auf eine eigene Seite („/anmeldung/“) bekommt jetzt den Jahrgang davor (`/2027/anmeldung/`); vorher zeigte er ins Leere.
- `make pruefen`: prüft die Phasennamen und meldet `phase` zusammen mit `ab`/`bis` als Fehler.
- Anleitung: `AUFGABEN.md` (Hinweis in der Seitenleiste), Kopf von `data/hinweise.yaml`.
