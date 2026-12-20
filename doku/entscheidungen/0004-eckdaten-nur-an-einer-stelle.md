# 0004: Eckdaten nur an einer Stelle

- **Status:** angenommen, teilweise abgelöst durch [0044](0044-jede-angabe-nur-einmal-pflegen.md) (Punkt: Ausnahme für Reisekosten und Sprache)
- **Datum:** vor 2026-12-18, nachgetragen am 2026-12-18

## Kontext

Datum, Preise, Ticketstart und Links standen früher an vielen Stellen im Text. Bei Änderungen wurde leicht eine Stelle vergessen.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung, siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

- Eckdaten, Preise, Links und Menü stehen nur in `data/konferenz.yaml`.
- Im Text werden sie mit dem Shortcode `{{% wert "name" %}}` eingesetzt.
- Abgeleitete Werte (Jahr, Datumstexte, Wochentage, `preis_vor_ort` …) berechnet `layouts/partials/konferenz.html`; sie werden nicht von Hand gepflegt.

## Folgen

- Ein falscher Name im Shortcode bricht den Bau mit Meldung ab.
- `make pruefen` meldet Werte, die noch fest im Text stehen.
- Ausnahme mit Pflegehinweis: Reisekostenbeihilfe und Konferenzsprache stehen im Call for Papers und in der FAQ; Änderungen an beiden Stellen nachziehen.
