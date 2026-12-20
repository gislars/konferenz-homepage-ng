# 0057: Unterseiten ergeben sich aus dem Feld `nav`, ohne Hugo-Menüs

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** löst [0019](0019-schema-und-aufteilung-der-konferenzdaten.md) teilweise ab (Punkt: Hugo-Menüs für das Redesign vorgemerkt); ergänzt [0014](0014-schrittweise-freischalten.md) und [0025](0025-menue-und-raeume-bleiben.md)

## Kontext

Das Menü steht als Liste `menue` in `data/konferenz.yaml` ([0025](0025-menue-und-raeume-bleiben.md)). Für das Redesign waren Hugo-Menüs vorgemerkt ([0019](0019-schema-und-aufteilung-der-konferenzdaten.md)), um Unterseiten (z. B. Bildungszeit unter Anmeldung, Apps unter Programm) abzubilden. Unterseiten waren bisher nur über „Zurück“-Links und Links im Text verbunden. Seiten werden schrittweise freigeschaltet ([0014](0014-schrittweise-freischalten.md)); ein Menü darf nie auf eine noch nicht veröffentlichte Seite zeigen.

## Möglichkeiten

1. **Hugo-Menüs** (`pageRef`, Untermenüs): Standard in Hugo, aber eine zweite Stelle neben `menue` und eigene Regeln für nicht freigeschaltete Seiten.
2. **Unterseiten von Hand im Menü eintragen:** doppelte Pflege.
3. **Unterseiten aus dem vorhandenen Feld `nav`:** Seiten mit demselben `nav` wie ein Menüpunkt gehören zu dessen Bereich; die Liste entsteht beim Bau aus den veröffentlichten Seiten.

## Entscheidung

Möglichkeit 3. Das Menü bleibt die Liste `menue`. Seiten mit demselben `nav` wie die Seite eines Menüpunkts sind dessen Unterseiten. Sie erscheinen unter dem aktiven Menüpunkt (auch auf dem Handy) und als Liste am Ende der Bereichsseite. Auf einer Unterseite steht über dem Titel ein Verweis auf den Bereich, statt eines „Zurück“-Links. Nur veröffentlichte Seiten erscheinen; Sponsorenseiten zählen nicht als Unterseiten.

## Folgen

- Code: `layouts/partials/bereich.html`, `layouts/partials/unterseiten.html`, `leiste.html`.
- Eine neue Unterseite braucht nur das passende `nav:` im Front Matter; Reihenfolge über `weight:`.
- Hugo-Menüs werden nicht eingeführt.
