# 0047: Dunkelmodus folgt dem Gerät, mit Umschalter in der Fußzeile

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam

## Kontext

Viele stellen ihr Gerät dunkel ein, vor allem abends und auf dem Handy. Die Website war nur hell. Sponsorenlogos sind meist für hellen Hintergrund gemacht; ein dunkles Logo je Sponsor kann das Orgateam nicht einholen. Farben stehen nur in CSS-Variablen (Regel `gestaltung`).

## Möglichkeiten

1. **Kein Dunkelmodus:** keine Arbeit, aber grell auf dunkel eingestellten Geräten.
2. **Nur automatisch nach der Einstellung des Geräts:** kein Bedienelement, aber keine Wahl für die, die es anders wollen.
3. **Automatisch und zusätzlich ein Umschalter** „Automatisch / Hell / Dunkel“, der die Wahl im Browser speichert.

Für Logos: eigene Dunkel-Logos (verworfen, nicht zu beschaffen) oder Logos auf heller Fläche.

## Entscheidung

Möglichkeit 3. Die Website folgt der Einstellung des Geräts; ein Umschalter in der Fußzeile erlaubt „Automatisch“, „Hell“ und „Dunkel“ und speichert die Wahl im Browser (`localStorage`, keine Übertragung). Ohne JavaScript bleibt die Seite hell, der Umschalter erscheint nicht ([0041](0041-ohne-javascript-nutzbar.md)). Logos und Grafiken stehen im Dunkelmodus auf heller Fläche, Fotos nicht.

## Folgen

- Dieselben Farbvariablen mit dunklen Werten (`:root[data-farbe="dunkel"]` in `assets/css/site.css`); neue Farben brauchen immer beide Werte (`CONTRIBUTING.md`). Text auf Orange hat eine eigene Variable, damit Knöpfe lesbar bleiben.
- `make pruefen` misst den Kontrast in beiden Modi.
- `prefers-reduced-motion`: nichts zu tun, die Seite hat keine Animationen.
- Die Speicherung der Wahl im Browser gehört in die Datenschutzerklärung (offen, `2027/OFFENE-FRAGEN.md`).
