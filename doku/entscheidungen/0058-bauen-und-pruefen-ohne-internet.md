# 0058: Bauen und Prüfen kommen ohne Internet aus, Abfragen bei fremden Diensten nur auf ausdrücklichen Aufruf

- **Status:** angenommen, ergänzt durch [0064](0064-abgeholte-angaben-in-der-sponsordatei.md) (Kopien in der Sponsordatei) und [0065](0065-zwischenspeicher-fuer-downloads.md) (Zwischenspeicher)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** löst [0045](0045-website-fuehrt-beim-cfp.md) teilweise ab (Punkt: `make pruefen` vergleicht mit pretalx)

## Kontext

Nach [0045](0045-website-fuehrt-beim-cfp.md) verglich `make pruefen` bei jedem Lauf den CfP-Text und die Einreichungsarten in pretalx mit der Website. Damit fragte die Prüfung ungefragt einen fremden Dienst ab, lokal ebenso wie bei jedem Pull Request und jedem Push auf GitHub.

Bauen und Prüfen laufen sehr oft, von Hand und automatisch. Jede Abfrage im Netz erzeugt dabei Datenverkehr und Last bei einem Dienst, der nicht zum Projekt gehört, und macht das Ergebnis von dessen Erreichbarkeit abhängig. Gebraucht wird das Netz dafür nicht: Alles, was die Website zum Bauen braucht, liegt im Repository. Daten von außen (Fahrplan, Dienstleisterliste) werden schon heute mit eigenen Befehlen geholt und als Kopie abgelegt.

## Möglichkeiten

1. **Nur den Abgleich mit pretalx herausnehmen:** löst den Einzelfall, verhindert aber nicht, dass ein späteres Skript wieder ungefragt Dienste abfragt.
2. **Allgemeiner Grundsatz für alle Skripte:** Bauen und Prüfen arbeiten ohne Internet; was einen fremden Dienst braucht, ist ein eigener Befehl, den man bewusst aufruft.
3. **Abgleiche mit fremden Diensten ganz streichen:** spart den Aufwand, aber nichts erinnert mehr daran, dass zum Beispiel pretalx eine Kopie des CfP-Textes hat.

## Entscheidung

Möglichkeit 2. Skripte und Vorlagen des Projekts fragen fremde Server nie ungefragt ab.

- **Bauen und Prüfen** (`make bauen`, `make vorschau`, `make pruefen` und die Prüfung auf GitHub) brauchen kein Internet und greifen auf keinen Dienst außerhalb des eigenen Rechners zu. Auch Vorlagen laden beim Bau nichts aus dem Netz.
- **Was Daten von einem fremden Dienst holt oder mit ihm abgleicht,** ist ein eigener Befehl, der nur auf ausdrücklichen Aufruf läuft und im Namen oder in der Beschreibung sagt, dass er Internet braucht (wie `make fahrplan`, `make dienstleister`, `make pretalx-abgleich`). Geholte Daten werden als Kopie im Repository abgelegt, damit der Bau ohne Netz auskommt.
- **Gibt es zu einem Befehl einen Abgleich mit einem fremden Dienst,** wird er als zweiter Befehl umgesetzt (wie `make pretalx-text` und `make pretalx-abgleich`) oder vergleichbar, aber nie als Teil von Bauen oder Prüfen.
- Ausgenommen ist das Einrichten der Werkzeuge (`make hugo-installieren`, Installation auf GitHub): Es lädt Programme, keine Inhalte, und läuft nur bei Bedarf.

## Folgen

- Der Abgleich mit pretalx ist jetzt `make pretalx-abgleich` (`werkzeug/pruefen.py --pretalx`). Abweichungen sind Hinweise; ist pretalx nicht erreichbar, meldet der Befehl einen Fehler. Die Anleitung „Call for Participation und pretalx abgleichen“ in `2027/AUFGABEN.md` nennt ihn als letzten Schritt.
- `make pruefen` meldet einen Fehler, wenn eine Vorlage beim Bau Daten aus dem Netz lädt (`resources.GetRemote`).
- Chromium darf beim Prüfen nur den eigenen Rechner erreichen (`--host-resolver-rules` in `werkzeug/pruefung/browser.py`).
- Die Regel steht für Entwickelnde in `CONTRIBUTING.md` unter „Grundsätze“.
- Nachteil: Eine Abweichung zu einem fremden Dienst fällt erst auf, wenn jemand den Abgleich startet.
