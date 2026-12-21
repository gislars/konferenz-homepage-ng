# 0065: Zwischenspeicher für heruntergeladene Daten, bis zum Löschen

- **Status:** angenommen
- **Datum:** 2026-12-21
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0058](0058-bauen-und-pruefen-ohne-internet.md) und [0064](0064-abgeholte-angaben-in-der-sponsordatei.md)

## Kontext

`make fahrplan` und `make dienstleister` laden bei jedem Aufruf neu herunter, auch bei `-ansehen` oder wenn man nach einer Korrektur von Hand nur neu eintragen will. Ohne Internet geht gar nichts.

## Möglichkeiten

1. **Immer neu laden** wie bisher.
2. **Zwischenspeicher mit Ablaufzeit** (z. B. eine Stunde): aktuell, aber schwer nachvollziehbar, wann geladen wird.
3. **Zwischenspeicher bis zum Löschen**, mit `DOWNLOAD=1` zum Neuladen.

## Entscheidung

Möglichkeit 3. Die Werkzeuge legen das Heruntergeladene in `zwischenspeicher/` im Jahrgangsordner ab und verwenden es, bis jemand die Datei löscht oder `DOWNLOAD=1` angibt (`make fahrplan DOWNLOAD=1`). Damit niemand unbemerkt alte Daten einträgt, nennt die Ausgabe jedes Mal, wann die Datei geladen wurde, warnt ab einem Tag und zeigt den Befehl zum Neuladen.

- **Sichtbarer Ordner, nicht in Git** (`.gitignore`): Wer neu laden will, findet die Datei; kein Punkt-Ordner.
- **Herkunft gespeichert:** Stammt die Datei von einer anderen Adresse (z. B. beim neuen Jahrgang mitkopiert), wird neu geladen.
- **Ohne Internet** wird eine vorhandene Datei verwendet, mit Hinweis auf ihr Alter.
- **Nur Nötiges:** Vom Fahrplan bleiben Titel, Art, Beginn, Raum und je Person Name und Biografie (für die Vorschläge). Diese personenbezogenen Angaben liegen nur lokal.

`make pretalx-abgleich` nutzt keinen Zwischenspeicher, weil es gerade den aktuellen Stand in pretalx prüfen soll.

## Folgen

- Code: `werkzeug/zwischenspeicher.py`, genutzt von `werkzeug/fahrplan.py` und `werkzeug/dienstleister.py`; `Makefile` reicht `DOWNLOAD=1` als `--download` weiter.
- Anleitung: `AUFGABEN.md` (Vorträge von Sponsoren, Open Source), `doku/betrieb.md` (neuer Jahrgang: `zwischenspeicher` löschen).
