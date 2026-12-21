# 0029: Auf dem Handy schmale Kopfzeile mit Knopf „Menü“, Seitenleiste nach dem Inhalt

- **Status:** angenommen, ergänzt durch [0036](0036-kein-ticketknopf-in-der-handy-kopfzeile.md) (kein Ticketknopf in der Kopfzeile), [0052](0052-umbruchpunkte-in-em.md) (Umbruchpunkte in em) und [0055](0055-abschnitte-im-handy-menue.md) (Abschnitte im Handy-Menü), teilweise abgelöst durch [0031](0031-mitlaufende-kopfzeile-auf-dem-handy.md) (Punkte: nicht mitlaufende Kopfzeile, Ort in der Kopfzeile) und [0054](0054-menueknopf-mit-symbol.md) (Punkte: Beschriftung „Menü“, Knopf per `hidden`)
- **Datum:** 2026-12-19

## Kontext

Unter 900 px stand die ganze Desktop-Seitenleiste (Logo, Name, acht Menüpunkte, Hinweis, Ticketstatus) als Block **über** dem Inhalt. Nach jedem Seitenwechsel sah man auf dem Handy nur das Menü; die Überschrift lag erst am Ende des ersten Bildschirms (z. B. 912 von 915 px). Handys im Querformat bekamen die Desktop-Ansicht. Befunde, Messungen und Quellen: Mobil-Review vom 2026-12-18 (Bericht im Git-Verlauf).

## Möglichkeiten

1. **Knopf „Menü“ (Disclosure) in einer schmalen Kopfzeile:** `<button aria-expanded>` im `<nav>`, wenige Zeilen JavaScript. Ohne JavaScript bleibt das Menü offen. Gängiges, von WCAG (Technik SCR28) beschriebenes Muster.
2. **Nur „Menü ↓“ als Sprung zum Menü nach dem Inhalt:** ohne JavaScript, aber ungewohnt; am Desktop käme der Fokus erst nach dem Inhalt ins Menü.
3. **Umsortieren nur per CSS** (`order`, `display: contents`): sichtbare Reihenfolge weicht von der Lesereihenfolge ab (WCAG 1.3.2, 2.4.3). Verworfen.
4. **`<details>` als Menüknopf, Tab-Leiste unten, mitlaufende (sticky) Kopfzeile:** laut Recherche schlechter zugänglich bzw. riskant bei Zoom und Querformat. Verworfen.

## Entscheidung

Möglichkeit 1:

- **Desktop** (ab 901 px Breite und ab 501 px Höhe): Seitenleiste links; ihre Anordnung regelt [0030](0030-seitenleiste-desktop.md).
- **Handy** (bis 900 px Breite **oder** bis 500 px Höhe, also auch Querformat): schmale, nicht mitlaufende Kopfzeile mit kleinem Logo, Name, Ort, Datum und Knopf „Menü“ (44 px). Escape schließt das Menü und gibt den Fokus an den Knopf zurück. Der Knopf hat im HTML `hidden` und wird erst über die Klasse `js` (gesetzt in `kopf.html`) gezeigt; ohne JavaScript ist das Menü offen.
- **„Auf dieser Seite“** steht auf dem Handy aufklappbar am Anfang des Inhalts.
- **Ticketstatus** auf dem Handy nur auf der Startseite oben (eine Zeile mit Knopf), sonst nach dem Inhalt.
- **Nach dem Inhalt** (nur Handy): Hinweise, Ticketstatus, Platinsponsoren (nicht auf Start- und Sponsorenseite, die zeigen sie schon), „Nach oben zum Menü“.
- Menüpunkt der aktuellen Seite `aria-current="page"`, auf Unterseiten des Bereichs `aria-current="true"`.

Hinweise, Status und Platin-Logos werden dafür **zweimal** in die Seite geschrieben: in der Seitenleiste (nur Desktop) und nach dem Inhalt (nur Handy); die jeweils andere Fassung ist per CSS `display: none` und damit auch für Screenreader unsichtbar. Grund: Am Desktop muss die Seitenleiste eine zusammenhängende, mitlaufende Spalte bleiben, das geht mit einem Block nach `<main>` nicht ohne CSS-Umsortierung (Möglichkeit 3).

## Folgen

- Aufbau: `layouts/partials/leiste.html` (Kopf, Menü, Knopf-Skript, Seitenleiste am Desktop), `status.html`, `platin.html`, `toc.html` (je einmal Inhalt, an zwei Stellen eingebunden), `baseof.html` (Handy-Blöcke vor und nach `<main>`), Regeln in `assets/css/site.css` im Block `@media (max-width: 900px), (max-height: 500px)`.
- Neue Inhalte für die Seitenleiste gehören in eines dieser Partials, damit sie auf beiden Geräten erscheinen.
- `make pruefen` misst zusätzlich das Querformat (915 × 412) und warnt, wenn `<main>` erst unterhalb der Bildschirmmitte beginnt (Regel `handy`). Fremde Widgets, Karten und Videos müssen in `<div class="einbettung">` stehen (Regel `einbettung`), sonst verbreitern sie die Seite.
- Kein Ticketknopf in der Kopfzeile, auch nicht im Verkauf und in der Konferenzwoche: [0036](0036-kein-ticketknopf-in-der-handy-kopfzeile.md) (stand zuerst als Nachtrag hier).
