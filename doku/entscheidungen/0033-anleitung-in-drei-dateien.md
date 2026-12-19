# 0033: Anleitung nach Zielgruppe aufgeteilt

- **Status:** angenommen
- **Datum:** 2026-12-19
- **Entschieden von:** Orgateam

## Kontext

`2027/LIESMICH.md` war auf rund 4750 Wörter gewachsen. Sie mischte Rezepte für das Orgateam, Nachschlagetabellen, Gestaltungsregeln, Einrichtung für Admins und den Übergang von PHP. Ein Review (`doku/reviews/2026-12-19-liesmich-review.md`) fand außerdem Lücken für Neue: kein Einrichten, kein vollständiger Ablauf mit Git, nichts zu Links, Bildern, Sponsor ändern und Fehlermeldungen.

## Möglichkeiten

1. **Ein Dokument, gekürzt:** alles an einer Stelle, aber Admin-Teile werden weiter gebraucht und bleiben im Weg.
2. **Mehrere Dateien nach Zielgruppe:** kurze Anleitung, Referenz, Betrieb, Entwicklung. Risiko: Verweise brechen, Inhalte doppeln sich.

## Entscheidung

Möglichkeit 2:

- `README.md`: Einstieg auf GitHub, verweist auf die übrigen Dateien.
- `2027/LIESMICH.md`: Anleitung für alle, die Inhalte pflegen. Aufbau, Ablauf einer Änderung, einmal einrichten, geführte erste Änderung, Tabelle „Was ändere ich wo?“ mit Links in die Aufgaben, Fehlerhilfe, Glossar.
- `2027/AUFGABEN.md`: eine Anleitung je Aufgabe, nach Häufigkeit geordnet, jede mit Codebeispiel.
- `2027/REFERENZ.md`: Bausteine, Fristen-Schreibweisen, Phasen, Felder, Sponsoren-Details, Bildregeln, was `make pruefen` prüft.
- `doku/betrieb.md`: Veröffentlichen, neuer Jahrgang, Hugo-Version, Beta-Vorschau und Branch-Schutz, PHP-Übergang.
- `CONTRIBUTING.md`: Aufbau des Codes, Grundsätze, Gestaltung, neue Felder und Prüfregeln, Regel zu persönlichen Daten, Commits und Entscheidungen.

Feldbeschreibungen stehen in den Kommentaren der Dateien in `data/` und in `archetypes/sponsor.md`, nicht noch einmal in der Anleitung.

## Folgen

- Jede Angabe steht in genau einer Datei; die anderen verweisen, statt zu wiederholen.
- `make pruefen` prüft auch `AUFGABEN.md`, `REFERENZ.md`, `README.md` und `CONTRIBUTING.md` auf persönliche Daten.
- Platzhalter, die man ersetzen muss, stehen in Großbuchstaben (`SEITE`, `KURZNAME`), damit sie beim Kopieren in die Shell nichts anrichten.
- Neue Aufgaben kommen als Anleitung mit Codebeispiel in `AUFGABEN.md` und als Zeile in die Tabelle „Was ändere ich wo?“ der LIESMICH; Details in die Referenz.
- Nachteil: Es gibt mehr Dateien und mehr Verweise zwischen ihnen. Wer etwas ändert, muss die richtige Datei finden und Links nachziehen; `make pruefen` prüft nur Links auf der Website, nicht in der Doku.
