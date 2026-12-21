# 0034: Open-Source-Engagement der Sponsoren aus der Dienstleisterliste

- **Status:** angenommen, teilweise abgelöst durch [0064](0064-abgeholte-angaben-in-der-sponsordatei.md) (Projekte in der Sponsordatei statt in `data/dienstleister.json`)
- **Datum:** 2026-12-19
- **Entschieden von:** Orgateam
- **Überprüfen bei:** Klärung der offenen Frage, ob Angaben aus der Dienstleisterliste gezeigt werden dürfen

## Kontext

Für Besucher und für die Community ist interessant, welche Open-Source-Projekte ein Sponsor betreut oder mit entwickelt. Der FOSSGIS e.V. führt dazu die Dienstleisterliste (dienstleister.fossgis.de); dort tragen die Firmen ihre Projekte mit Rolle (Maintainer, Contributor, User) selbst ein. Die meisten Sponsoren stehen dort. Ein eigenes Feld in der Sponsorendatei würde dieselben Angaben ein zweites Mal pflegen.

## Möglichkeiten

1. **Eigenes Feld in der Sponsorendatei:** einfach, aber doppelte Pflege, und die Angaben veralten.
2. **Nur ein Link auf den Eintrag:** keine doppelte Pflege, aber auf der Profilseite selbst steht nichts.
3. **Abgleich per Skript wie bei pretalx (ADR 0008):** Ein Skript lädt die Liste, schlägt passende Einträge vor, legt eine Kopie in `data/` ab; die Orga schaltet frei.

## Entscheidung

Möglichkeit 3. `make dienstleister` (`werkzeug/dienstleister.py`) ordnet Sponsoren über die Domain von `website:` zu und trägt Vorschläge mit `aktiv: false` ein. Die Kopie `data/dienstleister.json` enthält nur die eingetragenen Sponsoren mit Name, Link und Projekten. Die Profilseite zeigt im Abschnitt „Open Source“ die Projekte, die die Firma betreut oder mit entwickelt, mit Quellenangabe und Link; Projekte, die sie nur einsetzt, nicht. Gebaut wird ohne Netz.

## Folgen

- Neues Feld `dienstleister:` (`name`, `aktiv`) in `archetypes/sponsor.md`, geprüft von `make pruefen`.
- Vor dem Veröffentlichen `make dienstleister` laufen lassen, damit die Projekte aktuell sind.
- Ob die Angaben auf der Konferenzseite gezeigt werden dürfen, ist noch offen (`doku/OFFENE-FRAGEN.md`); bis dahin bleiben alle Einträge auf `aktiv: false`.
- Die Schnittstelle der Liste ist nicht als öffentlich dokumentiert. Ändert sie sich, meldet das Skript einen Fehler; die Website zeigt dann den zuletzt geholten Stand.
