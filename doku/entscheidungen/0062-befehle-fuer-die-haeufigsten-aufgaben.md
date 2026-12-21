# 0062: Befehle für die häufigsten Aufgaben

- **Status:** angenommen; `make finden` am 2026-12-21 wieder entfernt
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** –

## Kontext

Die Commits der Jahrgänge 2024–2027 im alten Repository zeigen, welche Änderungen das Orgateam am häufigsten macht: Sponsoren (117), Programm (32), Anmeldung und Preise (31), Rahmenprogramm (30), Standort und Hotels (25), Team (23), Bildungszeit (15), Tippfehler (14), Helfen (14), FAQ (12). Ziel ist, dass genau diese Aufgaben ohne Vorwissen schnell und fehlerfrei gehen; wenn eine typische Änderung von etwa fünf Minuten auf eine sinkt, entlastet das das Orgateam spürbar. Ein Testlauf mit Agenten in der Rolle neuer Mitglieder zeigte, wo es hakte: Fotos und Logos aufbereiten, benennen und eintragen waren mehrere Schritte; die richtige Datei zu einem Tippfehler war schwer zu finden; Standort und Hotels standen in keiner Anleitung.

## Möglichkeiten

1. **Nur die Anleitung verbessern.**
2. **Je häufiger Aufgabe ein Befehl, der alle Schritte macht, dazu die Anleitung.**
3. **Zusätzlich ein Befehl, der Branch, Commit, Push und Pull Request anlegt.**

## Entscheidung

Möglichkeit 2. Neue Befehle neben `make sponsor`: `make logo KURZ=… LOGO=…` (Logo tauschen, altes Bild aufräumen), `make team NAME=… ROLLE=… FOTO=…` (Foto aufbereiten, Person vor den Teams eintragen), `make finden TEXT=…` (Datei, Zeile und Seite zu einem Text, auch in Vorlagen) und `make bildungszeit` ([0061](0061-bildungszeit-als-daten.md)). Wiederkehrende Links und Zahlen rund ums Helfen (Helfersystem, Helferchat, Matrix-Raum, Stunden für das Helferticket) stehen nach [0044](0044-jede-angabe-nur-einmal-pflegen.md) in `data/konferenz.yaml`. Standort, Anreise, Hotels und Karte bekommen einen Abschnitt in `AUFGABEN.md`.

Möglichkeit 3 ist zurückgestellt: Ein Befehl, der pusht und Pull Requests anlegt, braucht eine eigene Abwägung.

## Folgen

- Code: `werkzeug/logo.py`, `team.py`, `finden.py`, Ziele im `Makefile`; `data/team.yaml` hat eine Zeile `# Teams`, vor der neue Personen landen; Schema für `helfen_stunden` und die neuen Links.
- Jeder Befehl prüft seine Angaben vorher und meldet in Klartext, was fehlt; ersetzte oder gelöschte Dateien nennt er.
- Anleitung: `AUFGABEN.md` (Welche Datei?, Sponsor ändern, Medienpartner, Team, Standort), `LIESMICH.md` (Tabelle), `CONTRIBUTING.md` (Werkzeuge).
- Ein zweiter Testlauf mit den zehn Themen soll zeigen, wie viel Zeit es spart.
