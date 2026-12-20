# 0031: Auf dem Handy bleibt die Kopfzeile im Hochformat beim Scrollen oben stehen

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** löst [0029](0029-handy-kopfzeile-und-menue.md) teilweise ab (Punkte: nicht mitlaufende Kopfzeile, Ort in der Kopfzeile; verworfene Möglichkeit „mitlaufende Kopfzeile“)

## Kontext

Nach [0029](0029-handy-kopfzeile-und-menue.md) scrollt die Kopfzeile mit dem Menüknopf auf dem Handy weg. Auf langen Seiten (FAQ, Helfen, Call for Participation) erreicht man das Menü dann nur über „Nach oben zum Menü“ am Ende oder durch langes Zurückscrollen; wer mitten in der Seite ist, verliert die Orientierung. Der Entwurf stand seit 2026-12-19 als reservierte Nummer 0031 bereit, wurde auf dem Stand des Redesigns neu gebaut, von zwei unabhängigen Gutachten bewertet und auf einem Android-Handy getestet, auch mit vergrößerter Systemschrift.

0029 hatte die mitlaufende Kopfzeile verworfen, weil sie bei Zoom und im Querformat riskant sei: Sie kann viel vom Bildschirm verdecken und Sprungziele überdecken. Diese Einwände sind hier gelöst: Die Kopfzeile läuft nur im Hochformat mit, ihre tatsächliche Höhe wird gemessen und für Sprungziele freigehalten, und `make pruefen` warnt, wenn sie zu hoch wird.

## Möglichkeiten

1. **So lassen (0029):** einfach, aber auf langen Seiten ist das Menü weg.
2. **Mitlaufende Kopfzeile im Hochformat:** schmale Leiste bleibt oben stehen, im Querformat scrollt sie weg, weil dort die Höhe knapp ist.
3. **Kopfzeile nur beim Hochscrollen einblenden:** spart Fläche, springt aber unruhig und ist schwer vorhersehbar. Abgelehnt.
4. **Höhenschwelle statt Hochformat** (mitlaufen nur ab einer Mindesthöhe): Große Systemschrift vergrößert auf dem Handy die ganze Seite, die Kopfzeile würde gerade dann wegscrollen, wenn sie am meisten hilft. Verworfen.

## Entscheidung

Möglichkeit 2:

- Im Hochformat auf dem Handy bleibt die Kopfzeile beim Scrollen oben stehen. Bedingung ist das Hochformat, keine Höhenschwelle. Im Querformat scrollt sie weg.
- Die Kopfzeile ist schmal: Logo (auf sehr schmalen Bildschirmen ausgeblendet), Name, Datum. Der Ort steht auf dem Handy nicht mehr darin, auch ohne JavaScript und im Querformat.
- Sprungziele bleiben frei: Die Höhe der Kopfzeile wird gemessen, nicht geschätzt.
- Nur mit JavaScript läuft die Kopfzeile mit. Ohne JavaScript ist das Menü offen und nichts läuft mit ([0041](0041-ohne-javascript-nutzbar.md)).

Ein größeres Datum in der Kopfzeile ist abgelehnt. Knopf und Menü regeln [0054](0054-menueknopf-mit-symbol.md) und [0055](0055-abschnitte-im-handy-menue.md).

## Folgen

- Code: `layouts/partials/leiste.html` (Messen der Höhe als `--kopf-h`), `assets/css/site.css` (Block `orientation: portrait`).
- „Nach oben zum Menü“ ist ausgeblendet, solange die Kopfzeile stehen bleibt; im Querformat und ohne JavaScript bleibt es.
- `make pruefen` (Regel `handy`) prüft Mitlaufen im Hochformat, Wegscrollen im Querformat, die Höhe (Warnung über 15 % des Bildschirms) und ob Sprungziele verdeckt sind.
- Nachteil: Ein schmaler Streifen des Bildschirms ist dauerhaft belegt. Ein Test auf dem iPhone steht noch aus (`2027/OFFENE-FRAGEN.md`).
- Die zweite reservierte Nummer 0032 (eigene Handy-Schriftskala) ist verworfen und hat keine Datei; es gilt [0051](0051-schriftgroessen-in-rem.md).
