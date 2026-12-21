# 0064: Angaben aus pretalx und der Dienstleisterliste in der Sponsordatei, mit Kennzeichen

- **Status:** angenommen, ergänzt durch [0065](0065-zwischenspeicher-fuer-downloads.md) (Zwischenspeicher)
- **Datum:** 2026-12-21
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** löst [0034](0034-open-source-engagement-aus-dienstleisterliste.md) teilweise ab (Kopie in `data/dienstleister.json`), ergänzt [0008](0008-automatik-schlaegt-vor.md) und [0058](0058-bauen-und-pruefen-ohne-internet.md)

## Kontext

`make fahrplan` und `make dienstleister` legten ihre Kopien als `data/fahrplan.json` (alle Programmpunkte) und `data/dienstleister.json` ab. Gebraucht werden davon nur Titel, Zeit, Raum und Art der Vorträge von Sponsoren und die Projekte der Sponsoren aus der Dienstleisterliste. Zwei zusätzliche Dateien, die niemand liest und die nicht von Hand geändert werden dürfen, widersprechen „eine Datei pro Sache“ (0005). Zugleich soll man eine abgeholte Angabe von Hand berichtigen können, ohne dass der nächste Lauf sie überschreibt.

## Möglichkeiten

1. **Wie bisher JSON-Kopien in `data/`.**
2. **Angaben in die Sponsordatei schreiben**, mit einem Kennzeichen, das zeigt, was ein Werkzeug eingetragen hat.
3. **Nur Code und Link**, ohne abgeholte Angaben: Zeit, Raum und Projekte fehlen auf der Website.
4. **Beim Bauen abfragen:** widerspricht 0058.

## Entscheidung

Möglichkeit 2. Die Werkzeuge schreiben nur, was die Website zeigt, in die Sponsordatei: unter `vortraege:` je Eintrag `titel`, `art`, `beginn`, `raum`; unter `dienstleister:` die Listen `betreut` und `unterstuetzt` mit `titel` und `url`. Ein Kennzeichen pro Eintrag (`# make fahrplan, DATUM` hinter dem Code, `# make dienstleister, DATUM` hinter dem Namen; Datum der letzten Änderung) zeigt, dass das Werkzeug ihn pflegt und aktuell hält.

- **Von Hand ändern:** Kennzeichen löschen. Das Werkzeug lässt den Eintrag dann unverändert und meldet Abweichungen nur im Terminal.
- **Zurück zur Automatik:** `# make fahrplan` bzw. `# make dienstleister` wieder anfügen (Datum ergänzt das Werkzeug) oder die abgeholten Zeilen löschen.
- Ein Eintrag ohne abgeholte Angaben (z. B. von Hand mit `code` und `aktiv` angelegt) wird ausgefüllt und gekennzeichnet.
- `aktiv` setzt immer das Orgateam, nie ein Werkzeug.

Links bilden die Vorlagen aus `links.pretalx` bzw. `links.dienstleister` in `data/konferenz.yaml`.

## Folgen

- `data/fahrplan.json` und `data/dienstleister.json` entfallen; die bisherigen Angaben wurden übertragen.
- Ein bestätigter Vortrag erscheint erst, wenn `titel` und `beginn` eingetragen sind; `make pruefen` warnt, solange sie fehlen. Die Prüfung, ob ein Code noch im Fahrplan steht, macht jetzt `make fahrplan` (braucht Internet).
- Code: `werkzeug/fahrplan.py`, `werkzeug/dienstleister.py`, `layouts/sponsor/single.html`, `archetypes/sponsor.md`, `werkzeug/pruefung/sponsoren.py` (Felder; Datum im Kennzeichen zählt nicht als Vorjahr).
- Anleitung: `AUFGABEN.md` (Vorträge von Sponsoren zuordnen, Open-Source-Engagement), `doku/betrieb.md` (neuer Jahrgang).
