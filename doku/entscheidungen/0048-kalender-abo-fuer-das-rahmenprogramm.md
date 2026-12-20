# 0048: Kalenderdatei zum Abonnieren nur für das Rahmenprogramm

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0044](0044-jede-angabe-nur-einmal-pflegen.md) (Termine aus einer Quelle)

## Kontext

Teilnehmende möchten Termine in ihren Kalender übernehmen. Das Vortragsprogramm hat pretalx mit eigenem Kalenderexport. Die Termine des Rahmenprogramms (Treffen, Exkursionen, Abendveranstaltung) stehen nur auf der Website, in `data/rahmenprogramm.yaml`.

## Möglichkeiten

1. **Kein Kalender:** Termine von Hand übertragen.
2. **Ein Termin je Download-Knopf:** viele Dateien, Änderungen kommen nicht an.
3. **Eine Kalenderdatei für das ganze Rahmenprogramm,** zum Abonnieren und zum Herunterladen, erzeugt aus denselben Daten wie die Seite.
4. **Zusätzlich das Vortragsprogramm:** doppelt zu pretalx. Verworfen.

## Entscheidung

Möglichkeit 3. Hugo erzeugt beim Bau eine iCalendar-Datei mit allen Terminen des Rahmenprogramms. Die Seite Rahmenprogramm verlinkt sie zum Abonnieren (`webcal://`) und zum Herunterladen. Abgesagte Termine bleiben mit Status „abgesagt“ in der Datei, damit Kalender sie entfernen.

## Folgen

- Code: `layouts/partials/rahmenprogramm-ics.html`, `ics-text.html`, Link im Shortcode `rahmenprogramm`. Ende eines Termins aus `zeitangabe` („X–Y Uhr“), Ort aus dem Treffpunkt der Exkursion.
- Jeder Termin hat eine feste Kennung aus dem Anker; weitere Termine eines Eintrags bekommen `<anker>-2`, `<anker>-3` usw. Anker dürfen nicht doppelt sein (`make pruefen`, Regeln `rahmenprogramm` und `kalender`).
- Änderungen erreichen Abonnierende erst nach dem nächsten Veröffentlichen ([0015](0015-veroeffentlichen-von-hand.md)) und dem nächsten Abruf ihres Kalenders.
