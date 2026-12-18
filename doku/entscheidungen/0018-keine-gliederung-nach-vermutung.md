# 0018: Keine Gliederung nach Vermutung: Termine nur aus dem Rahmenprogramm

- **Status:** angenommen
- **Datum:** 2026-12-18

## Kontext

Die Vorlagen bauten den fertigen Seitentext nach Mustern um: Ein Abschnitt (`###`) mit mindestens zwei Zwischenüberschriften (`####`) wurde zur Terminliste mit Zeitspalte, eine Uhrzeit im Titel wanderte in diese Spalte, und ein Abschnitt mit „hinweis“ irgendwo in der Überschrift bekam eine eigene Klasse. Gedacht war das für das Rahmenprogramm. Es traf aber auch Seiten ohne Termine (Standort, AGB, Datenschutz): Ihr Text stand eingerückt neben einer leeren Zeitspalte. Die Termine des Rahmenprogramms schreibt niemand von Hand; der Shortcode `rahmenprogramm` erzeugt sie aus `data/rahmenprogramm.yaml` und weiß also schon, dass es Termine sind.

## Möglichkeiten

1. **Der Shortcode gibt die Termine fertig aus**, die Erkennung entfällt.
2. **Die Erkennung verschärfen** (nur mit Uhrzeit): bleibt eine Vermutung, eine Überschrift mit „ab 18 Uhr“ löst sie wieder aus.
3. **Nur das Aussehen entschärfen** (Zeitspalte nur mit Zeit): leere Einrückung weg, die Vermutung bleibt.
4. **Ein Kennzeichen für die Orga** (Attribut oder eigener Shortcode): mehr zu lernen und zu pflegen.

## Entscheidung

Möglichkeit 1. Die Termin-Darstellung erzeugt allein der Shortcode `rahmenprogramm`. Auf allen anderen Seiten ist `####` eine gewöhnliche Zwischenüberschrift. Allgemein gilt: Die Vorlagen gliedern den Text nur nach festen Regeln (`###` wird ein Abschnitt), nicht nach Vermutungen über seinen Inhalt. Die Hinweis-Klasse und die Klassen `teil--schritt` und `seite-termine` entfallen; sie wurden nirgends gestaltet.

## Folgen

- Für die Orga ändert sich nichts: Das Rahmenprogramm wird weiter in `data/rahmenprogramm.yaml` gepflegt.
- Termine mit Zeitspalte gibt es nur dort. Wer anderswo Termine braucht, nimmt das Rahmenprogramm oder schreibt die Zeit in den Text.
- Code: `layouts/shortcodes/rahmenprogramm.html` (Ausgabe der Termine), `layouts/partials/teil.html` und `aufbereiten.html` (nur noch Abschnitte); `layouts/partials/eintrag.html` ist entfallen.
- Das Umwandeln von Listenpunkten in Fragen ist aus demselben Grund entfallen, siehe [0017](0017-aufklappbare-eintraege-per-shortcode.md).
