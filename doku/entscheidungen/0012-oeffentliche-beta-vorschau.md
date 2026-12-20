# 0012: Öffentliche Beta-Vorschau auf GitHub Pages

- **Status:** angenommen, ergänzt durch [0039](0039-vorschau-fuer-fremde-pull-requests-nur-mit-label.md) (Vorschau für Pull Requests von außen) und [0046](0046-testparameter-nur-lokal-und-in-der-beta.md) (Testparameter nur lokal und in der Beta)
- **Datum:** 2026-12-18

## Kontext

Wer Änderungen prüfen will, soll nichts lokal installieren müssen. Gleichzeitig darf niemand die Vorschau mit der gültigen Konferenz-Website verwechseln, solange 2027 noch aus PHP kommt (siehe [0002](0002-statische-website-mit-hugo.md)).

## Möglichkeiten

1. **Privates Repository mit geschützter Vorschau:** Pages mit Zugriffsschutz gibt es nur bei GitHub Enterprise; auf dem kostenlosen Konto veröffentlicht Pages aus privaten Repositorys gar nicht.
2. **Privates Repository ohne Online-Vorschau:** gebaute Seite nur als Download oder lokal.
3. **Öffentliches Repository mit deutlich gekennzeichneter Vorschau.**

## Entscheidung

Möglichkeit 3.

- Nach jedem Push auf `main` mit bestandener Prüfung erscheint die Seite unter `https://<organisation>.github.io/<repository>/`, jeder Pull Request unter `…/pr-<nummer>/` (Branch `gh-pages`).
- Vorschauen werden mit `HUGO_ENVIRONMENT=vorschau` gebaut: Leiste „Beta-Entwicklung – das ist nicht die aktuelle Website der FOSSGIS-Konferenz“ auf jeder Seite mit Link auf die gültige Website, „[Beta]“ im Browsertitel, `noindex` für Suchmaschinen.
- Entwickelt und getestet wird lokal; gepusht wird nur auf ausdrückliche Ansage.

## Folgen

- Alles im Repository ist öffentlich, auch Testdaten und Entwürfe.
- Die echte Website (`make bauen`) zeigt die Leiste nie.
- Einrichtung und Workflows: `doku/betrieb.md`, „Beta-Vorschau auf GitHub“, `layouts/partials/beta-hinweis.html`.
