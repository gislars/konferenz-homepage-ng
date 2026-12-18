# 0022: Links öffnen keinen neuen Tab

- **Status:** angenommen
- **Datum:** 2026-12-18

## Kontext

Bisher öffnete jeder Link auf eine fremde Adresse (`http…`) einen neuen Tab, ohne Hinweis: im Text, auf den Sponsorenseiten und in den Hinweisboxen. Das Layout-Review (W8) bemängelte das.

## Möglichkeiten

1. **Externe Links weiter in neuem Tab, aber gekennzeichnet** (Symbol und unsichtbarer Text „öffnet neuen Tab“, „intern“ über die Adresse der Website bestimmt): Die Konferenzseite bleibt offen; dafür Gestaltungsaufwand und eine unscharfe Grenze (pretalx, andere Jahrgänge, voll ausgeschriebene eigene Adressen).
2. **Alle Links bleiben im Tab:** Zurück-Knopf funktioniert, kein unangekündigter Wechsel für Screenreader und Handy; wer einen neuen Tab möchte, öffnet ihn selbst.

## Entscheidung

Möglichkeit 2. Kein Link öffnet einen neuen Tab, weder aus Vorlagen noch aus dem Text.

## Folgen

- `target="_blank"` ist aus `render-link.html`, `hinweise.html` und `sponsor/single.html` entfernt.
- `make pruefen` (Regel `neuer-tab`) meldet ein `target="_blank"` im Inhalt als Fehler, etwa aus HTML im Markdown.
- Die vom Review vorgeschlagene Prüfung „`target="_blank"` mit Hinweis“ entfällt.
