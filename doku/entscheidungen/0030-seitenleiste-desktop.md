# 0030: Seitenleiste am Desktop: Abschnitte im Menü, Ticketstatus darunter, Werbezone unten

- **Status:** angenommen, teilweise abgelöst durch [0055](0055-abschnitte-im-handy-menue.md) (Punkt: Abschnitte der Seite nur am Desktop im Menü)
- **Datum:** 2026-12-19
- **Überprüfen bei:** Redesign (Farbe der Hinweis-Boxen, Größe des Kopfs)

## Kontext

Die Seitenleiste am Desktop bestand von oben nach unten aus Logo und Name, Hauptmenü, Hinweis (z. B. OpenStreetMap-Schulungen), „Auf dieser Seite“, Ticketstatus und Platinsponsoren. Dabei stand Werbung zwischen zwei Navigationen, und die Navigation war zweigeteilt. Außerdem war die Leiste auf langen Seiten deutlich höher als das Fenster (Call for Papers: 1532 px bei 900 px Fensterhöhe). Ticketstatus und Platin-Logos sah man erst, wenn man die Leiste selbst scrollte.

## Möglichkeiten

1. **Abschnitte ins Menü einhängen:** „Auf dieser Seite“ steht eingerückt unter dem aktuellen Menüpunkt; darunter Ticketstatus, unten die Werbezone. Eine Navigation, keine Werbung dazwischen.
2. **„Auf dieser Seite“ aus der Leiste nehmen:** am Desktop an den Anfang des Inhalts oder als rechte Spalte. Kurze Leiste, aber Abschnitte weniger präsent; eine dritte Spalte nimmt dem Text Breite.
3. **Nur umsortieren:** löst die Werbung zwischen den Menüs, nicht die Zweiteilung und nicht die Höhe.

## Entscheidung

Möglichkeit 1:

- Die Abschnitte der aktuellen Seite hängen als eingerückte Liste unter dem markierten Menüpunkt, auch auf Unterseiten eines Bereichs (z. B. Call for Papers unter „Programm“). Bei vielen Abschnitten scrollt nur diese Liste (höchstens 40 % der Fensterhöhe).
- Seiten ohne Menüpunkt (AGB, Datenschutz) zeigen „Auf dieser Seite“ als eigenen Block unter dem Menü.
- Der Ticketstatus folgt direkt auf das Menü. Ist die Leiste höher als das Fenster, bleibt er am unteren Rand der Leiste sichtbar.
- Hinweise aus `data/hinweise.yaml` und Platinsponsoren bilden die Werbezone am unteren Ende der Leiste, durch eine Linie abgesetzt.
- Hinweis-Boxen sind grün (Fläche `--hinweis-flaeche` #acdb8b, Schrift `--hinweis-text` #2c5712, Kontrast etwa 5,3:1), wie bisher auf der PHP-Seite. Orange bleibt Navigation und Handlung vorbehalten; Werbung ist so auf einen Blick als solche erkennbar. Die beiden Farben gelten nur für Hinweis-Boxen; ob das Grün bleibt, entscheidet das Redesign.
- Das Handy (ADR 0029) bleibt unverändert: dort ist „Auf dieser Seite“ aufklappbar vor dem Inhalt, die Abschnitte erscheinen nicht im Menü.

## Folgen

- Code: `layouts/partials/leiste.html` (Menü mit Abschnitten, `leiste__status`, `werbezone`), `layouts/partials/toc.html` mit `art` = `menue`, `leiste` oder `handy`, Regeln in `assets/css/site.css`.
- Auf langen Seiten (FAQ, Call for Papers) ist die Leiste weiterhin höher als das Fenster; die Werbezone sieht man dort erst beim Scrollen der Leiste. Ob Platinsponsoren dauerhaft in der Leiste stehen, ist ohnehin offen (`OFFENE-FRAGEN.md`).
- Mehr Platz gäbe ein kleinerer Kopf (Logo und Name nehmen etwa 260 px ein); das gehört zum Redesign.
