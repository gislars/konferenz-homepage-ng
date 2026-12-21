# 0008: Automatik schlägt vor, freigeschaltet wird von Hand

- **Status:** angenommen, ergänzt durch [0064](0064-abgeholte-angaben-in-der-sponsordatei.md) (Kennzeichen für abgeholte Angaben)
- **Datum:** vor 2026-12-18, nachgetragen am 2026-12-18

## Kontext

Manches lässt sich automatisch ermitteln, aber nicht sicher: Welche Vorträge im Fahrplan gehören zu einem Sponsor? Ein Firmenname in einer Biografie kann auch einen früheren Arbeitgeber meinen.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung, siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

Skripte machen nur Vorschläge; sichtbar wird etwas erst, wenn ein Mensch es freischaltet. Beispiel: `make fahrplan` trägt gefundene Vorträge mit `aktiv: false` in die Sponsorendatei ein, die Orga setzt nach Prüfung `aktiv: true`. Abgelehnte Vorschläge bleiben mit `aktiv: false` stehen und kommen nicht wieder.

## Folgen

- Automatik nur dort, wo sie verlässlich ist; im Zweifel lieber ein Vorschlag mehr als ein falscher Eintrag auf der Website.
- Belege mit persönlichen Daten zeigt das Skript nur im Terminal (siehe [0010](0010-keine-personendaten-in-doku-und-code.md)).
