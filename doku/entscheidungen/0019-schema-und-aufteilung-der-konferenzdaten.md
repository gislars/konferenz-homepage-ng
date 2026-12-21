# 0019: Schema für konferenz.yaml, feste Adressen in hugo.toml, Jobbörse als Datei

- **Status:** angenommen, teilweise abgelöst durch [0057](0057-unterseiten-ohne-hugo-menues.md) (Punkt: Hugo-Menüs für das Redesign vorgemerkt)
- **Datum:** 2026-12-18

## Kontext

Ein Review von `data/konferenz.yaml` (verglichen mit der Hugo-Dokumentation, dem Hugo-Forum und einem großen Konferenzprojekt mit Hugo) bestätigte den Aufbau im Wesentlichen und schlug Verbesserungen vor. Ziele: Neue im Orgateam sollen Fehler schon beim Schreiben sehen, `konferenz.yaml` soll nur enthalten, was die Orga jedes Jahr anfasst, und lange Texte sollen nicht als YAML-Text in Anführungszeichen stehen.

## Möglichkeiten

Jeweils umsetzen oder nicht; die abgelehnten bzw. verschobenen Vorschläge stehen unter „Entscheidung“.

## Entscheidung

- **JSON-Schema** `werkzeug/konferenz.schema.json` beschreibt alle Felder (erlaubt, Pflicht, Art, kurze Erklärung). Die erste Zeile von `konferenz.yaml` verweist darauf, damit Editoren beim Schreiben helfen. Es ist die **einzige** Liste der erlaubten Felder: `make pruefen` liest sie daraus und behält nur die verständlichen Meldungen und Querprüfungen (Wochentag, vorhandene Seiten, genau ein reguläres Ticket …).
- **Feste Adressen** ohne jährliche Entscheidung (Impressum, Liste aller Konferenzen, Skript des Ticketshops) stehen unter `[params]` in `hugo.toml`, nicht mehr in `konferenz.yaml`.
- **Zusammengehöriges als Block:** `ort` (`name`, `adresse`, `detail`) und `foto` (`datei`, `alt`, `nachweis`).
- **Jobbörse** als eigene Datei `content/jobboerse.md` ohne eigene Seite (`build: render: never`); sichtbar ohne `draft: true`, wie andere Inhalte auch. `dank` und `veranstalter` bleiben in `konferenz.yaml`, weil sie kurz sind.
- **Zeitzone** `Europe/Berlin` in `hugo.toml`, damit Datumsangaben ohne Uhrzeit auch beim Bau auf GitHub (UTC) eindeutig sind.
- **Nicht umgesetzt:** `fahrplan.json` nach `assets/` (klein und von mehreren Vorlagen gebraucht); Preise als Zahl und Mehrjahres-Projekt (siehe 0016 und 0003).
- **Für das Redesign vorgemerkt** (`doku/redesign.md`, abgeschlossen, im Git-Verlauf): Hugo-Menüs statt `menue` in den Daten; `config/vorschau/` statt `hugo.Environment` in den Vorlagen.

## Folgen

- Ein neues Feld wird im Schema eingetragen (sonst meldet `make pruefen` es als unbekannt), in den Vorlagen verwendet und als Kommentar in `konferenz.yaml` erklärt. Die Kommentare bleiben, weil nicht jede Person einen Editor mit Schema-Unterstützung nutzt.
- `make pruefen` meldet jetzt auch Tippfehler in den obersten Feldern und in den Blöcken, nicht nur in den Listen.
- Die Jobbörse kann nicht mit „TT.MM.“ veröffentlicht werden (Regel `jobboerse`).
