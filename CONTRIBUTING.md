# Mitarbeiten am Code

Für alle, die Aussehen, Vorlagen, Werkzeuge oder Workflows ändern. Wer nur Inhalte pflegt (Texte, Termine, Sponsoren), braucht die [LIESMICH](2027/LIESMICH.md); Einrichtung, Ablauf mit Pull Request und Glossar stehen dort und gelten hier genauso.

## Aufbau

| Ordner | Inhalt |
|---|---|
| `2027/content/` | Texte der Seiten (Markdown) |
| `2027/data/` | Eckdaten, Fristen, Menü, Team, Rahmenprogramm, Hinweise (YAML) |
| `2027/layouts/` | Vorlagen: `_default/` Seitengerüst, `partials/` Bausteine der Seiten, `shortcodes/` Bausteine im Text, `sponsor/` Profilseite |
| `2027/assets/css/site.css` | das gesamte CSS |
| `2027/static/` | Bilder und PDFs; Bilder stehen Hugo zusätzlich als `assets/static/` zur Verfügung (Verkleinern beim Bau) |
| `2027/archetypes/` | Vorlagen für neue Dateien (`make sponsor`) |
| `2027/werkzeug/` | Python-Skripte: Prüfung (`pruefen.py` ruft die Prüfungen in `pruefung/` auf, siehe [Python-Skripte](#python-skripte)), Bilder (`bild.py`), Fahrplan (`fahrplan.py`), Open-Source-Engagement aus der Dienstleisterliste (`dienstleister.py`), neue Sponsorendatei (`sponsor.py`), Logo tauschen (`logo.py`), Person ins Team (`team.py`), Bildungszeit (`bildungszeit.py`), Datei zu einem Text finden (`finden.py`), CfP-Text für pretalx (`pretalx_text.py`), Prüfung des Codes (`code_pruefen.py`), Gemeinsames wie Seitenkopf lesen und Felder setzen (`gemeinsam.py`), Zwischenspeicher für Downloads (`zwischenspeicher.py`), Schema für `konferenz.yaml` |
| `.github/workflows/` | Prüfung und Beta-Vorschau auf GitHub ([Betrieb](doku/betrieb.md#beta-vorschau-auf-github)) |
| `doku/` | Betrieb, Entscheidungen (ADRs), Reviews |

Berechnete Werte (Datumstexte, Wochentage, Preise) entstehen in `layouts/partials/konferenz.html`; Shortcodes und Vorlagen lesen sie von dort.

Vorlagen unterscheiden drei Hugo-Umgebungen über `hugo.Environment`: `production` (`make bauen`, die echte Website), `vorschau` (Beta-Vorschau auf GitHub, Leiste „Beta-Entwicklung“) und `entwuerfe` (`make vorschau-entwuerfe`, zeigt `draft: true` und `{{< entwurf >}}` markiert; Markierungen in `layouts/partials/beta-hinweis.html` und `layouts/shortcodes/entwurf.html`). `make vorschau` läuft als `development` und zeigt wie die echte Website nichts Verborgenes.

## Grundsätze

Die Website wird von einem ehrenamtlichen Orgateam gepflegt. Jede Änderung muss das Pflegen einfacher machen, nicht schwerer. Die Begründungen stehen in den [Entscheidungen](doku/entscheidungen/README.md).

- **Jede Angabe an einer Stelle** (ADR 0004): Werte kommen aus `data/`, nie fest in Vorlage oder Text.
- **Eine Datei pro Sache, Felder vorausgefüllt** (ADR 0005): Neue Felder bekommen einen Kommentar und in Vorlagen den Wert `""`.
- **Automatik schlägt vor, Menschen schalten frei** (ADR 0008).
- **Jede Regel ist eine Prüfung** (ADR 0009): Neue Regeln bekommen in `werkzeug/pruefung/` eine Prüfung mit einer Meldung, die sagt, was zu tun ist.
- **Inhalt statt Darstellung in `data/`** (ADR 0016).
- **Bauen und Prüfen ohne Internet** (ADR 0058): Kein Skript und keine Vorlage fragt beim Bauen oder Prüfen einen fremden Server ab. Was Daten von einem Dienst holt oder mit ihm abgleicht, ist ein eigener `make`-Befehl, der nur auf Aufruf läuft und sagt, dass er Internet braucht (z. B. `make fahrplan`, `make pretalx-abgleich`); geholte Daten liegen als Kopie im Repository.
- **Barrierefrei** (Ziel WCAG 2.2 AA) und auf dem Handy bedienbar; `make pruefen` misst beides mit Chromium.

## Gestaltung

Schriftgrößen, Farben und Schnitte stehen nur in `assets/css/site.css`; die Skala (`--text-xs` bis `--text-xxxl`), die Farben und die Schnitte 400/700 sind oben in der Datei erklärt.

- Neue Regeln nutzen nur diese Variablen, keine festen Werte.
- Dunkelmodus: Jede Farbvariable, die im Dunkeln anders aussehen muss, bekommt ihren dunklen Wert im Block `:root[data-farbe="dunkel"]` direkt darunter; eigene Regeln für dunkel gibt es nur für Logos (helle Fläche). Ein- und Ausschalten steuert das Script in `layouts/partials/kopf.html` (Einstellung des Geräts oder Wahl in der Fußzeile). `make pruefen` misst den Kontrast hell und dunkel.
- `make pruefen` meldet Werte außerhalb der Skala, in `site.css` und auf den fertigen Seiten. Welche Kombinationen vorkommen: `python3 werkzeug/pruefen.py --stile`.
- **Bilder** in Vorlagen immer über `layouts/partials/bild.html` einbinden, mit der größten Anzeigegröße (`b`, `h`); Hugo verkleinert sie beim Bau und setzt `srcset`, `width` und `height`. Bilder im Markdown-Text laufen automatisch darüber (`_markup/render-image.html`). `make pruefen` warnt, wenn ein Bild mehr als dreimal so breit ausgeliefert wie angezeigt wird.

## Kommentare in Dateien für das Orgateam

Gilt für `data/*.yaml` und `archetypes/sponsor.md`. Die Kommentare beschreiben die Felder, die Anleitung beschreibt die Abläufe (ADR 0033); Maßstab ist ein neues Orgamitglied ohne Vorwissen.

- **Kopf:** eine Zeile, wofür die Datei da ist, und `Mehr: AUFGABEN.md#…`, wenn es eine Anleitung gibt.
- **Je Feld eine Zeile:** Bedeutung, Format oder erlaubte Werte, was „leer“ bewirkt. Pflichtfelder beginnen mit „Pflicht:“, der Kopf sagt „Übrige Felder optional.“; was Pflicht ist, bestimmt die Prüfung (`pruefen.py`, Schema), nicht der Kommentar.
- **Nur, was man dem Wert nicht ansieht**, und Fallen („anker nie ändern“). Nicht, wo der Wert überall erscheint, und keine Abläufe.
- **Keine Wiederholung:** Was die Doku ausführlich erklärt, bekommt einen Verweis statt einer Kopie.
- **Sprache:** Deutsch, kurze Satzteile, Feldnamen wie in der Datei, Beispiele mit Platzhaltern (ADR 0010).
- **Länge:** höchstens 120 Zeichen je Zeile.
- **Aktuell halten:** Wer ein Feld oder sein Verhalten ändert, ändert den Kommentar mit.

## Neues Feld in `konferenz.yaml`

1. Feld mit Kommentar in `data/konferenz.yaml` eintragen.
2. In `werkzeug/konferenz.schema.json` aufnehmen; daraus liest `make pruefen` die erlaubten Felder, und Editoren zeigen es beim Schreiben an.
3. Berechnete Werte in `layouts/partials/konferenz.html` ergänzen, für den Text in der [Referenz](2027/REFERENZ.md#werte-im-text).

## Python-Skripte

Die Skripte in `werkzeug/` brauchen nur Python 3.12 mit PyYAML und Pillow; das Orgateam kommt damit ohne weitere Werkzeuge aus. Ausnahme ist `php-uebertragen.py` (nur bis Hugo live ist, siehe [Betrieb](doku/betrieb.md)), das zusätzlich `pandoc` und `beautifulsoup4` mit `lxml` braucht. Jedes Skript beschreibt am Anfang, was es tut; `python3 werkzeug/SKRIPT.py --help` zeigt die Optionen.

Regeln für die Skripte, die das Orgateam aufruft:

- **Erst prüfen, dann schreiben:** Alle Angaben, Dateien und Zeilen prüfen, bevor etwas geschrieben oder kopiert wird, damit bei einem Fehler keine halbe Arbeit liegen bleibt.
- **Meldungen in Klartext** mit `sys.exit("…")`, nie ein Traceback für einen Bedienfehler. Das `Makefile` hängt an diese Befehle `$(OHNE_MAKE_FEHLER)` an, damit make danach nicht noch „Fehler 1“ meldet.
- **Gemeinsames aus `gemeinsam.py`:** Seitenkopf lesen (`seitenkopf`), Sponsoren mit Profilseite (`sponsordateien`), ein Feld setzen ohne Kommentar zu verlieren (`feld_setzen`), JSON laden. Dateien werden über Zeilen geändert, nicht über YAML, damit Kommentare bleiben; Einträge daher über YAML erkennen (mit oder ohne Anführungszeichen), nur zum Ändern Zeilen suchen.
- **Nur ansehen** heißt überall `--ansehen` (`make …-ansehen`).

`make pruefen` ruft `werkzeug/pruefen.py` auf. Das Skript liest nur die Optionen und ruft die Prüfungen in fester Reihenfolge auf; die Prüfungen selbst stehen nach Bereichen im Ordner `werkzeug/pruefung/`:

| Datei | prüft |
|---|---|
| `basis.py` | nichts selbst: Projektordner, Regeln an einer Stelle (Dateinamen, Sponsorenstufen, Handygrößen, Kontrast, erlaubte fremde Dienste `FREMDE_HOSTS`), Funde sammeln (`fund`) und ausgeben, Hilfen wie `zeile`, `kopfdaten`, `felder_pruefen` |
| `inhalte.py` | Texte in `content/` und `site.css`: doppelte Felder, Entwürfe, Überschriften, Freischaltung, Einbettungen, Fragen, E-Mail-Adressen, persönliche Daten in Doku und Code, Schriftbild im CSS |
| `daten.py` | Dateinamen, Seitenköpfe, Menü und `data/` (Team, Formate, Rahmenprogramm, Hinweise, Bildungszeit) |
| `konferenz.py` | `data/konferenz.yaml`: Felder nach dem Schema, Sponsorenanzeige, Fristen, Konferenzwoche, Listen |
| `sponsoren.py` | Sponsorenseiten in `content/sponsor/` |
| `seiten.py` | Bau mit Hugo, dann die fertigen Seiten: Links, Anker, Bilder, HTML, fremde Dienste, Kalender, Testmodus |
| `browser.py` | Messungen in Chromium: Handy-Ansicht, Kontrast, Tippziele, Schriftbild, Bildgrößen |
| `pretalx.py` | Abgleich mit pretalx (nur `--pretalx`) |

Eine neue Prüfung kommt als Funktion `pruefe_…` in das passende Modul, meldet mit `fund(stufe, ort, regel, text)` und wird in `main()` von `pruefen.py` aufgerufen; was mehrere Module brauchen, gehört nach `basis.py`.

Direkt aufgerufen kennt `pruefen.py` diese Optionen:

- `--schnell`: ohne Chromium. Dann fehlen alle Messungen im Browser: Handy-Ansicht (seitliches Verschieben, Kopfzeile, Menüknopf, Sprungziele), Kontrast hell und dunkel, Tippziele, Schriftbild nach der Skala und zu groß ausgelieferte Bilder. Diese Messungen sind der größte Teil der Laufzeit (gemessen im Dezember 2026: rund 1 statt 5 Sekunden). Vor dem Pull Request ohne `--schnell` prüfen.
- `--streng`: Warnungen zählen wie Fehler.
- `--stile`: listet zusätzlich alle Kombinationen aus Schriftgröße, Schnitt und Farbe auf den fertigen Seiten (siehe [Gestaltung](#gestaltung)).
- `--pretalx`: nur der Abgleich mit pretalx, braucht Internet; dafür gibt es `make pretalx-abgleich`.

Für die Entwicklung gibt es zusätzlich drei Prüfwerkzeuge. Sie sind optional und für `make pruefen` nicht nötig.

| Werkzeug | prüft |
|---|---|
| [ruff](https://docs.astral.sh/ruff/) | Python-Skripte in `werkzeug/`: Regeln und Schreibweise |
| [actionlint](https://github.com/rhysd/actionlint) | Workflows in `.github/workflows/`: Syntax, Ausdrücke, Shell-Befehle (mit shellcheck, falls installiert) |
| [zizmor](https://docs.zizmor.sh/) | Workflows: Sicherheit (Rechte, Einschleusen von Code, festgelegte Versionen der Actions) |

- `make code-pruefen` lässt alle drei laufen (`werkzeug/code_pruefen.py`), `make code-formatieren` ordnet die Skripte und behebt, was ruff selbst beheben kann. Beide Befehle stehen bewusst nicht in der Übersicht von `make`.
- Die Versionen stehen in `pyproject.toml` im Hauptordner unter `[dependency-groups]`, dort auch die Regeln für ruff; die Einstellungen für zizmor in `.github/zizmor.yml`. Genommen wird ein installiertes Werkzeug in genau dieser Version, sonst `uvx` aus [uv](https://docs.astral.sh/uv/), das es beim ersten Aufruf lädt und zwischenspeichert, ohne virtuelle Umgebung im Projekt. Fehlt beides, gibt es nur einen Hinweis.
- Auf GitHub läuft dieselbe Prüfung im Workflow „Website prüfen“; ein Fund dort lässt den Pull Request scheitern.
- Neue Version: in `pyproject.toml` ändern, dann `make code-formatieren` und `make code-pruefen`.
- Gewollte Ausnahmen stehen mit Begründung direkt an der Stelle (`# shellcheck disable=…`, `# zizmor: ignore[…]`).
- Docstrings im Google-Stil; Funktionen und Klassen haben mindestens eine Zeile, die sagt, wozu sie da sind.

## Keine persönlichen Daten in Doku und Code

Namen von Vortragenden, Team und Sponsoren dürfen auf der Website stehen (`content/`, `data/`). In der Doku (`README.md`, diese Datei, `LIESMICH.md`, `REFERENZ.md`, `doku/`), in `Makefile`, `werkzeug/`, `layouts/`, `hugo.toml` und den Workflows stehen keine echten Namen, E-Mail-Adressen oder Telefonnummern, auch nicht als Beispiel oder Kommentar. Platzhalter: „Vorname Nachname“, „Beispiel GmbH“, `info@beispiel.de`, `+49 30 123456`, pretalx-Code `ABCDEF`. `make pruefen` meldet E-Mail-Adressen und Telefonnummern als Fehler (ADR 0010).

## Commits, Pull Requests, Entscheidungen

- Commit-Nachricht: eine kurze deutsche Betreffzeile, die sagt, was sich ändert.
- Vor dem Pull Request `make pruefen` ohne Fehler, bei Änderungen an `werkzeug/` auch `make code-pruefen`; Änderungen am Aussehen auch in der Vorschau auf dem Handy ansehen.
- Ändert sich Aufbau, Vorlage oder Werkzeug grundsätzlich, eine Entscheidung festhalten ([so geht's](doku/entscheidungen/README.md)). Angenommene Entscheidungen nicht umschreiben, sondern durch eine neue ablösen.
- Doku mitändern: Überblick und Einstieg in die LIESMICH, Anleitungen je Aufgabe nach `AUFGABEN.md`, Nachschlagewissen in die Referenz, Betrieb nach `doku/betrieb.md`, Entwicklung hierher. Jede Angabe nur an einer Stelle.
