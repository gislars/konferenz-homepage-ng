# 0002: Statische Website mit Hugo statt PHP, live ab 2028

- **Status:** angenommen
- **Datum:** vor 2026-12-18, nachgetragen am 2026-12-18

## Kontext

Die Konferenz-Website bestand bisher aus PHP-Dateien, ein Ordner pro Jahr. Texte, Eckdaten und Gestaltung waren darin vermischt; Änderungen setzten HTML- und PHP-Kenntnisse voraus.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung, siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

- Die Website wird mit Hugo als **statische Seite** gebaut: Texte als Markdown in `content/`, Eckdaten in `data/`, Gestaltung in `layouts/` und `assets/`. `make bauen` erzeugt fertiges HTML in `public/`, das ohne PHP auf dem Server liegt.
- Die neue Website wird in einem **eigenen Repository** entwickelt (am 2026-12-18 aus dem alten Repository ausgekoppelt). So stört die Entwicklung das bisherige Setup nicht, und das alte Repository bleibt frei von Entwicklungswerkzeugen, Prüfskripten und Zwischenständen. Die PHP-Jahrgänge bleiben im alten Repository.
- **Live geht Hugo erst mit dem Jahrgang 2028.** Die Seite 2027 kommt weiter aus den PHP-Dateien; der Hugo-Jahrgang 2027 dient zum Aufbau und Test.
- Die jetzige Gestaltung („Layout A“) ist ein Platzhalter; das Design wird vor 2028 festgelegt.

## Folgen

- Bis zum Wechsel überträgt `werkzeug/php-uebertragen.py` Änderungen aus den PHP-Seiten; das Skript wird gelöscht, sobald Hugo live ist.
- Zeitabhängiges kann nicht mehr auf dem Server entschieden werden (siehe [0006](0006-zeitabhaengiges-im-browser.md), [0015](0015-veroeffentlichen-von-hand.md)).
