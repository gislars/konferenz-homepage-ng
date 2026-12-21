# Mitarbeiten am Code

Für alle, die Aussehen, Layouts, Werkzeuge oder Workflows ändern. Einrichtung, Ablauf mit Pull Request und Begriffe stehen in der [LIESMICH](doku/LIESMICH.md) und gelten hier genauso. Zusätzlich gebraucht: Chromium für die volle Prüfung und [uv](https://docs.astral.sh/uv/) für `make code-pruefen`.

## Aufbau

| Ordner (im Jahrgang) | Inhalt |
|---|---|
| `layouts/` | `_default/` Seitengerüst, `partials/` Teile der Seiten, `shortcodes/` Shortcodes |
| `layouts/partials/konferenz.html` | berechnete Werte (Datumstexte, Wochentage, Preise) |
| `assets/css/site.css` | das gesamte CSS, Skala und Farben oben erklärt |
| `archetypes/` | Vorlagen für neue Dateien |
| `werkzeug/` | Python-Skripte; `pruefen.py` mit den Prüfungen in `pruefung/` |

Hugo-Umgebungen: `production` (`make bauen`), `vorschau` (Beta-Vorschau, Leiste „Beta-Entwicklung“), `entwuerfe` (`make vorschau-entwuerfe`). `make vorschau` zeigt wie die echte Website nichts Verborgenes.

## Grundsätze

Die Begründungen stehen in den [Entscheidungen](doku/entscheidungen/README.md).

- **Jede Angabe an einer Stelle:** Werte kommen aus `data/`, nie fest in Layout oder Text.
- **Automatik schlägt vor, Menschen schalten frei.**
- **Jede Vorgabe wird geprüft:** Was das Orgateam beachten muss, prüft `make pruefen`; die Meldung sagt, was zu tun ist.
- **Ohne Internet bauen und prüfen:** Daten von fremden Diensten holt nur ein eigener `make`-Befehl.
- **Fremde Dienste nur nach Zutun:** erlaubte Hosts in `FREMDE_HOSTS` (`werkzeug/pruefung/basis.py`); ein neuer muss vorher in die Datenschutzerklärung.
- **Barrierefrei und auf dem Handy bedienbar;** ohne JavaScript nutzbar.
- **Gestaltung nur über Variablen** in `site.css`: Farben, `--text-*`, Schnitte 400/700; dunkle Werte im Block `:root[data-farbe="dunkel"]`. Bilder in Layouts über `partials/bild.html`.

## Kommentare in Dateien für das Orgateam

Für `data/*.yaml` und `archetypes/`: oben eine Zeile zum Zweck und `Mehr: doku/AUFGABEN.md#…`; je Feld eine Zeile mit Bedeutung und erlaubten Werten; keine Abläufe; höchstens 120 Zeichen je Zeile. Wer ein Feld ändert, ändert den Kommentar mit.

## Rezepte

- **Neues Feld in `konferenz.yaml`:** mit Kommentar eintragen, in `werkzeug/konferenz.schema.json` aufnehmen, berechnete Werte in `konferenz.html`.
- **Neuer Shortcode:** `layouts/shortcodes/NAME.html`, erste Zeile ein Kommentar zu Zweck und Aufruf; Werte über `partialCached "konferenz.html" "k"`. In der [Referenz](doku/REFERENZ.md#werte-im-text) eintragen.
- **Neues `make`-Ziel:** Skript in `werkzeug/` mit `--help`; im `Makefile` in der passenden Gruppe (`##@`) mit `## Erklärung`; braucht es Internet, steht das dabei.
- **Neue Prüfung:** Funktion `pruefe_…` im passenden Modul in `werkzeug/pruefung/`, melden mit `fund(stufe, ort, regel, text)`, in `main()` von `pruefen.py` aufrufen, Regelnamen in der [Referenz](doku/REFERENZ.md#was-make-pruefen-prüft) ergänzen.

## Skripte

- Nur Python mit PyYAML und Pillow; erst alles prüfen, dann schreiben.
- Bedienfehler mit `sys.exit("…")` in Klartext, nie ein Traceback.
- Dateien über Zeilen ändern, damit Kommentare bleiben; Hilfen dafür in `gemeinsam.py`.
- Nur ansehen heißt überall `--ansehen`.
- `pruefen.py --schnell` (ohne Chromium), `--streng` (Warnungen als Fehler), `--stile` (alle Schriftkombinationen).

Vor Abschluss: `make code-pruefen` (ruff, actionlint, zizmor, Links und `make`-Ziele in der Doku; läuft auch auf GitHub), `make code-formatieren` ordnet die Skripte. Versionen in `pyproject.toml`.

## Keine persönlichen Daten in Doku und Code

Echte Namen, E-Mail-Adressen und Telefonnummern nur in `content/` und `data/`, sonst nur Platzhalter: „Vorname Nachname“, „Beispiel GmbH“, `info@beispiel.de`, pretalx-Code `ABCDEF`. `make pruefen` meldet Verstöße.

## Commits und Doku

- Commit-Nachricht: eine kurze deutsche Betreffzeile.
- Vor dem Pull Request `make pruefen` ohne Fehler; Änderungen am Aussehen auch auf dem Handy ansehen.
- Doku mitändern, jede Angabe nur an einer Stelle: Abläufe in `doku/AUFGABEN.md`, Nachschlagen in `doku/REFERENZ.md`, Betrieb in `doku/betrieb.md`, Entwicklung hier. Kurz halten.
- Eine neue Entscheidung (ADR) nur, wenn es nicht anders geht; angenommene nicht umschreiben, sondern ablösen.
