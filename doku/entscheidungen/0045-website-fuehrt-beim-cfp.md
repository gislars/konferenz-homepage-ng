# 0045: Die Website führt beim Call for Participation, pretalx bekommt eine Kopie

- **Status:** angenommen, teilweise abgelöst durch [0058](0058-bauen-und-pruefen-ohne-internet.md) (Punkt: Abgleich mit pretalx in `make pruefen`)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0044](0044-jede-angabe-nur-einmal-pflegen.md) (eine Stelle je Angabe)

## Kontext

Der Ausschreibungstext des Call for Participation stand doppelt: auf der Website und in pretalx. Die beiden Fassungen liefen schon auseinander. Die pretalx-API kann diesen Text weder lesen noch schreiben, auch nicht mit Schlüssel; für Einreichungsarten kennt sie nur Name und Dauer. Ganz vermeiden lässt sich die zweite Fassung nicht, weil Einreichende den Text in pretalx sehen.

## Möglichkeiten

1. **pretalx führt, die Website übernimmt den Text:** ginge nur durch Auslesen der pretalx-Seite, unzuverlässig.
2. **Einreichungsarten aus pretalx abholen:** falsche Richtung, die Beschreibungen (Ticket, Fragezeit) fehlen in pretalx.
3. **Website führt, pretalx bekommt eine erzeugte Kopie,** und eine Prüfung meldet Abweichungen.

## Entscheidung

Möglichkeit 3. Der Text wird nur auf der Website geändert (`content/callforpapers.md`, `data/formate.yaml`, Textbausteine). `make pretalx-text` erzeugt daraus Markdown zum Einfügen in pretalx. Neue Formate oder Dauern werden zuerst in `data/formate.yaml` eingetragen und dann in pretalx gleich angelegt.

## Folgen

- Werkzeug: `werkzeug/pretalx_text.py`, Anleitung in `2027/AUFGABEN.md` („Call for Participation und pretalx abgleichen“).
- `make pruefen` vergleicht mit Internet den Text der öffentlichen CfP-Seite von pretalx und die Einreichungsarten (API) mit der Website und gibt Hinweise, solange etwas abweicht.
- Die erzeugten Links zeigen auf die Hugo-Website; eingefügt wird der Text, sobald diese Website im Betrieb ist ([0002](0002-statische-website-mit-hugo.md)).
- Nachteil: Das Einfügen in pretalx bleibt ein Schritt von Hand.
