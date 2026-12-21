# 0063: Angaben der Sponsoren für alle auf einmal ein- und ausblenden

- **Status:** angenommen
- **Datum:** 2026-12-21
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0014](0014-schrittweise-freischalten.md) und [0028](0028-sponsorenseite-fuer-firmen.md)

## Kontext

Die Seite eines Sponsors zeigt, was in seiner Datei `content/sponsor/<name>.md` steht: Standnummer, Vorträge, Stellenangebote und das Open-Source-Engagement aus der Dienstleisterliste; Platinsponsoren erscheinen zusätzlich in der Seitenleiste. Ausblenden ließ sich das nur je Sponsor, indem man den Wert leert oder `aktiv: false` setzt. Oft gilt aber für alle dasselbe: Die Standnummern sind vergeben, der Standplan ist noch nicht fertig; die Vorträge sind bestätigt, das Programm ist noch nicht veröffentlicht.

## Möglichkeiten

1. **Je Sponsor ausblenden:** Werte leeren, später wieder eintragen; fehleranfällig und viel Arbeit.
2. **Ein Schalter je Angabe für alle Sponsoren** in `data/konferenz.yaml`.

## Entscheidung

Möglichkeit 2: `sponsoren_zeigen:` mit `platin_leiste`, `stellen`, `dienstleister`, `vortraege` und `stand`, jeweils `true` oder `false`. Bei `false` erscheint die Angabe bei keinem Sponsor, auch wenn sie eingetragen und mit `aktiv: true` bestätigt ist. Fehlt der Block oder ein Schalter, erscheint alles wie bisher. Damit niemand sucht, warum eine eingetragene Angabe fehlt, nennt `make pruefen` bei jedem Schalter auf `false`, bei welchen Sponsoren dadurch etwas ausgeblendet ist.

`stellen` gilt für die Stellenangebote der Sponsoren (ihre Seiten und „Offene Stellen“ auf der Sponsorenseite). Die Jobbörse (Pinnwand im Foyer, digitale Jobbörse) ist ein eigener Bereich und wird wie andere Seiten freigeschaltet (0014).

## Folgen

- Code: `layouts/sponsor/single.html` (Stand, Vorträge, Stellen, Open Source), `layouts/shortcodes/stellen.html` (Offene Stellen), auf der Sponsorenseite umschlossen von `{{% sponsoren-zeigen "stellen" %}}`, damit bei `false` auch die Überschrift fehlt, `layouts/partials/platin.html` (Seitenleiste, auf dem Handy nach dem Inhalt), `layouts/shortcodes/ausstellung.html` (bei `stand: false` ohne Spalte „Stand“ und ohne die Einträge, die nur wegen ihres Stands in der Tabelle stehen).
- `make pruefen`: nur `true` oder `false`; Hinweis, was durch `false` ausgeblendet ist.
- Anleitung: `AUFGABEN.md` (Sponsor ändern), `REFERENZ.md` (Sponsoren), Kommentar in `data/konferenz.yaml`.
