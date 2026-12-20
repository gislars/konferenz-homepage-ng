# 0055: Das offene Menü auf dem Handy zeigt die Abschnitte der aktuellen Seite

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** löst [0030](0030-seitenleiste-desktop.md) teilweise ab (Punkt: „die Abschnitte erscheinen nicht im Menü“ auf dem Handy); ergänzt [0029](0029-handy-kopfzeile-und-menue.md)

## Kontext

Am Desktop hängen die Abschnitte der Seite unter dem aktuellen Menüpunkt ([0030](0030-seitenleiste-desktop.md)). Auf dem Handy standen sie nur als aufklappbares „Auf dieser Seite“ vor dem Inhalt; 0030 hält ausdrücklich fest, dass sie dort nicht im Menü erscheinen. Mit der mitlaufenden Kopfzeile ([0031](0031-mitlaufende-kopfzeile-auf-dem-handy.md)) ist das Menü überall erreichbar; ohne die Abschnitte darin müsste man für einen Sprung innerhalb der Seite trotzdem an den Anfang zurück.

## Möglichkeiten

1. **Nur „Auf dieser Seite“ vor dem Inhalt (bisher):** kein doppeltes Element, aber von der Mitte der Seite nicht erreichbar.
2. **Abschnitte auch im offenen Menü, wie am Desktop:** jede Stelle von überall erreichbar; das Menü wird auf langen Seiten länger.

## Entscheidung

Möglichkeit 2. Im offenen Menü stehen auf dem Handy unter dem aktuellen Menüpunkt die Abschnitte der Seite, wie am Desktop. Ein Tipp darauf springt zum Abschnitt und schließt das Menü. „Auf dieser Seite“ vor dem Inhalt bleibt. Nur mit JavaScript; ohne JavaScript ist das Menü immer offen und die Abschnitte stehen vor dem Inhalt.

## Folgen

- Code: `layouts/partials/leiste.html`, `assets/css/site.css` (`.menue__abschnitte`).
- Das Menü scrollt in sich, wenn es höher als der Bildschirm wird.
