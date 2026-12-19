# 0007: Entwürfe und nicht gezeigte Einträge

- **Status:** angenommen
- **Datum:** vor 2026-12-18, nachgetragen am 2026-12-18

## Kontext

Texte und Einträge werden oft vorbereitet, bevor sie erscheinen dürfen (z. B. FAQ-Antworten, die die Orga noch klärt, oder Medienpartner vom Vorjahr). Manche Einträge sollen gar keine eigene Seite haben.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung, siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

- **Textstellen**, die noch nicht erscheinen: `{{< entwurf >}} … {{< /entwurf >}}`. Der Shortcode gibt nichts aus; `make pruefen` listet offene Entwürfe als Hinweis.
- **Ganze Einträge** (Seite, Sponsor), die noch nicht gezeigt werden: `draft: true` im Front Matter; zum Veröffentlichen die Zeile löschen. Ganze Bereiche mit Unterseiten: `cascade:` mit `draft: true` ([0015](0015-veroeffentlichen-von-hand.md)).
- **Einträge ohne eigene Seite** (z. B. Medienpartner, Partner des Veranstalters): `build: render: never`; das Logo verlinkt direkt auf die Website des Partners.

## Folgen

Vorbereitetes bleibt im Repository sichtbar und geht beim Jahreswechsel nicht verloren. Wie bei [0006](0006-zeitabhaengiges-im-browser.md) gilt: Entwürfe stehen öffentlich im Repository.
