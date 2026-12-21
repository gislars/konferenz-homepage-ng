# Übergabe für Agenten: FOSSGIS-Konferenz-Website mit Hugo

Neubau der Website der FOSSGIS-Konferenz mit Hugo, in der Beta-Entwicklung. Am 2026-12-18 aus dem alten Repository `konferenz-homepage` ausgekoppelt (Fork von `fossgis/konferenz-homepage`, dort die PHP-Jahrgänge); hier liegt nur der Hugo-Teil. Jahrgangsordner heißen nach der Jahreszahl (`2027/`).

## Wo was steht

Vor Änderungen lesen:

- Doku für das Orgateam in `doku/`: `LIESMICH.md` (Einstieg, Glossar), `AUFGABEN.md` (Anleitungen), `REFERENZ.md` (Shortcodes, Felder, Prüfregeln), `OFFENE-FRAGEN.md` (lose Sammlung offener Punkte), `betrieb.md` (neuer Jahrgang, Hugo-Version, Beta-Vorschau, GitHub).
- Entwicklung (Aufbau, Grundsätze, Gestaltung, Rezepte, Skripte, Regeln für Doku): `CONTRIBUTING.md`.
- Entscheidungen: `doku/entscheidungen/` (Übersicht in `README.md`, Regeln in ADR 0035).
- Stand der Arbeit: `git log`, offene Pull Requests auf GitHub.

## Regeln

- **Sprache:** Antworten auf Deutsch, korrekt mit Umlauten. Code, Befehle und Fachbegriffe dürfen englisch bleiben.
- **Git:** Änderungen gehen per Pull Request nach `main`, nur mit grüner Prüfung `pruefen`. Entwickelt und getestet wird lokal (`make vorschau`, `make pruefen`); die Beta-Vorschau auf GitHub Pages aktualisiert sich erst durch einen Push.
- **Keine persönlichen Daten in Doku und Code:** Namen von Vortragenden, Team und Sponsoren dürfen auf der Website stehen (`content/`, `data/`), aber nie in `doku/`, `README.md`, `CONTRIBUTING.md`, `Makefile`, `werkzeug/`, `layouts/`, `archetypes/`, `hugo.toml`, Workflows, Kommentaren oder Beispielen. Beispiele nur mit Platzhaltern („Vorname Nachname“, „Beispiel GmbH“, `info@beispiel.de`, pretalx-Code `ABCDEF`). Das gilt auch für diese Datei.
- Kein `rm -rf` auf Variablen; Downloads nur mit Erlaubnis.
- **ADRs sparsam:** Neue Entscheidungen nur als ADR, wenn es absolut nötig ist und nicht anders geht; kleinere Regeln in `CONTRIBUTING.md` oder Kommentare. Angenommene ADRs nicht umschreiben (nur Status und redaktionelle Korrekturen wie Pfade), sondern ablösen.
- **Doku:** Nur Linux wird beschrieben (gewollt). Wie die fertige Website auf den Server kommt, ist offen und wird erst beschrieben, wenn es geklärt ist; die alte Live-Seite spielt in der Doku keine Rolle. Begriffe wie im Glossar der LIESMICH.

## Grundsätze für die Pflege durch das Orgateam

Ziel ist, das Orgateam zu entlasten; Bearbeiten muss auch für neue Mitglieder ohne Vorwissen verständlich sein.

- **Pro Sache genau eine Datei**, z. B. ein Sponsor = `content/sponsor/<name>.md` mit allen Angaben im Seitenkopf.
- **Felder vorausgefüllt** (Wert `""`, mit Kommentar); neue Dateien über `archetypes/` (`make sponsor`). Leere Felder erscheinen nicht.
- **Keine doppelten Angaben:** Jede Angabe nur an einer Stelle pflegen, mehrfach anzeigen ist erlaubt. Eckdaten in `data/konferenz.yaml`, im Text per `{{% wert "name" %}}`; berechnete Werte in `layouts/partials/konferenz.html`.
- **Nur verlässliche Automatik:** Skripte schlagen vor (z. B. `aktiv: false`), freigeschaltet wird von Hand.
- **Fehler verständlich melden:** `make pruefen` erklärt in Klartext, was zu tun ist.
- **Einheitliches Schriftbild:** Farben nur über CSS-Variablen, Schriftgrößen nur über `--text-*`, Schnitt nur 400/700 (Regel `gestaltung`). UX-freundlich und barrierearm.

## Arbeiten im Projekt

Alle Befehle im Jahrgangsordner `2027/`; `make` zeigt die Übersicht nach Gruppen.

- `make vorschau` (Vorschau unter `http://localhost:1313/2027/`), `make pruefen` (vor jedem Abschluss; ohne Chromium entfallen Handy, Kontrast und Tippziele).
- Nur für die Entwicklung, nicht in der Orgateam-Doku erwähnen: `make code-pruefen` (ruff, actionlint, zizmor und Links, Anker und `make`-Ziele in der Doku) und `make code-formatieren`; vor Abschluss von Änderungen an `werkzeug/`, Workflows oder Doku laufen lassen.
- Hugo-Version in `.hugo-version` (`make hugo-version`, `make hugo-installieren`).

