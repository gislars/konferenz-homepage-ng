# 0049: Web-Manifest je Jahrgang mit quadratischem Logo

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam

## Kontext

Wer die Website auf dem Handy zum Startbildschirm hinzufügt, bekam ein unscharfes oder abgeschnittenes Symbol und einen allgemeinen Namen. Ein Web-Manifest legt Name, Symbol und Farben dafür fest. Jeder Jahrgang ist eine eigene Website ([0003](0003-ein-ordner-pro-jahrgang.md)).

## Möglichkeiten

1. **Kein Manifest:** Browser raten Name und Symbol.
2. **Ein Manifest für alle Jahrgänge:** ein Eintrag auf dem Startbildschirm führt dann ins falsche Jahr.
3. **Ein Manifest je Jahrgang,** erzeugt aus Jahr und Logo in `data/konferenz.yaml`.

## Entscheidung

Möglichkeit 3. Jeder Jahrgang hat ein eigenes Manifest mit dem Jahr im Namen und Symbolen aus dem Logo des Jahrgangs. Das Logo muss dafür quadratisch sein. Es gibt keinen Offline-Modus und keinen Service Worker ([0038](0038-keine-jetzt-ansicht-kein-offline-modus.md) gilt weiter).

## Folgen

- Code: `layouts/partials/manifest.html`, eingebunden in `kopf.html`; Symbole 192 und 512 px werden beim Bau aus `logo` erzeugt.
- `make pruefen` meldet ein fehlendes Logo als Fehler und ein nicht quadratisches, zu kleines (unter 512 px) oder nicht als PNG, JPEG oder WebP gespeichertes als Warnung. Bei einem SVG- oder GIF-Logo entsteht kein Manifest; der Bau bricht deshalb nicht ab.
- Beim Anlegen eines neuen Jahrgangs braucht es ein quadratisches Logo (`doku/betrieb.md`).
