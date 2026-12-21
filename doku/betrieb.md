# Einrichtung und Betrieb

Für das Orgateam: Website veröffentlichen, neuen Jahrgang anlegen, Repository auf GitHub verwalten. Die tägliche Pflege steht in der [LIESMICH](../2027/LIESMICH.md), Details in der [Referenz](../2027/REFERENZ.md). Befehle laufen im Jahrgangsordner, wenn nicht anders angegeben. Großgeschriebene Platzhalter (SERVER, PFAD …) durch die echten Angaben ersetzen.

## Veröffentlichen

1. Neuesten Stand holen und prüfen:

   ```bash
   git switch main && git pull
   make pruefen                 # muss „0 Fehler“ melden
   ```

2. Bauen: `make bauen`. Das leert `public/` und legt dort die fertige Website ab. Entwürfe (`draft: true`) kommen nicht mit. Im Git-Klon liest Hugo dabei aus Git, wann jede Seite zuletzt geändert wurde (`lastmod` in der Sitemap); ohne Git, etwa aus einem ZIP-Download, fehlt nur diese Angabe.
3. Hochladen, zum Beispiel mit `rsync` (Zugang zum Server vergibt das Orgateam):

   ```bash
   rsync -av --delete public/ BENUTZER@SERVER:PFAD/2027/
   ```

   `--delete` entfernt auf dem Server, was es in `public/` nicht mehr gibt, etwa eine wieder verborgene Seite.
4. Kontrollieren: Startseite und die geänderte Seite im Browser aufrufen (Neuladen ohne Zwischenspeicher: Strg+Umschalt+R).

## Neuer Jahrgang

Der alte Jahrgang bleibt, wie er ist. Im Hauptverzeichnis des Repositorys:

1. `cp -r 2027 2028 && rm -rf 2028/public 2028/resources 2028/zwischenspeicher`, danach nur noch in `2028` arbeiten.
2. `.hugo-version`: aktuelle Hugo-Version eintragen (siehe unten), `make hugo-installieren`.
3. `hugo.toml`: in `baseURL` die Jahreszahl ändern. Feste Adressen, die sich selten ändern (Impressum, Liste aller Konferenzen, Skript des Ticketshops), stehen dort unter `[params]`.
4. `data/konferenz.yaml` von oben nach unten durchgehen: Ort, Gebäude mit Adressen (`ort.gebaeude`, das erste ist der Hauptort), Logo (quadratisch, mindestens 512 × 512 px; daraus entstehen auch das Symbol für den Startbildschirm und das Web-Manifest), Foto (daraus entsteht auch das Vorschaubild zum Teilen mit 1200 × 630 px, Bildmitte), Ticketstart, Konferenzbeginn und -ende, Fristen, Beschreibung, Woche, Preise, Extras, Menü, Satz `veranstalter`, alle Links. Jahr und Datumstexte rechnet die Website selbst aus.
5. `data/rahmenprogramm.yaml`, `data/team.yaml` und `data/hinweise.yaml` neu füllen.
6. `content/sponsor/` und `static/img/s/` leeren und neu befüllen; Veranstalter und Kooperationspartner nicht vergessen.
7. Texte in `content/` überarbeiten, ebenso die Jahreszahl in `LIESMICH.md`, `REFERENZ.md` und dieser Datei. `make pruefen` zeigt unter `vorjahr`, wo noch das alte Jahr steht, und meldet, wenn Ordner, `baseURL` und Datumsangaben nicht zusammenpassen.
8. `make pruefen` ohne Fehler, Pull Request, Vorschau ansehen.
9. Auf dem Server einmalig die Fehlerseite des neuen Jahrgangs eintragen, damit unbekannte Adressen sie zeigen, bei Apache z. B. `ErrorDocument 404 /2028/404.html`.

GitHub prüft immer den neuesten Jahrgangsordner.

## Hugo-Version

Die Version steht in `.hugo-version` (warum: ADR 0011). GitHub installiert genau diese; `make vorschau` und `make bauen` brechen mit einer Erklärung ab und `make pruefen` warnt, wenn lokal eine andere läuft. Aktualisiert wird nur bei Bedarf, als eigener Pull Request: Nummer in `.hugo-version` ändern, `make pruefen`, Vorschau ansehen.

```bash
make hugo-installieren   # lädt die Version aus .hugo-version nach ~/.local/bin, prüft die Prüfsumme
hash -r                  # damit ein schon offenes Terminal das neue Hugo findet
make hugo-version        # zeigt, ob die richtige Version gefunden wird
```

## Beta-Vorschau auf GitHub

Zwei Workflows in `.github/workflows/`:

- `website-hugo.yml` prüft bei jedem Pull Request und bei jedem Push auf `main` und baut die Vorschau.
- `website-vorschau.yml` veröffentlicht in den Branch `gh-pages` (Stand von `main` im Wurzelverzeichnis, Pull Requests in `pr-NUMMER/`) und schreibt den Link in den Pull Request. Bei jedem Push auf `main` löscht er die Vorschauen von Pull Requests, die gemergt oder geschlossen sind.

Vorschauen entstehen automatisch für Mitglieder des Repositorys. Bei Pull Requests von anderen (aus einem Fork) entsteht sie erst, wenn ein Mitglied die Änderung angesehen und das Label `vorschau` gesetzt hat; so kann niemand ungeprüft Inhalte unter der Adresse des Projekts veröffentlichen. Gebaut wird mit `HUGO_ENVIRONMENT=vorschau`: Das zeigt auf jeder Seite die Leiste „Beta-Entwicklung“ (`layouts/partials/beta-hinweis.html`), „[Beta]“ im Titel und sperrt Suchmaschinen aus. `make bauen` zeigt die Leiste nie.

### Einmalig einrichten

Mit Admin-Rechten im Repository. Die Workflows laufen nur, wenn sie auf dem Standard-Branch `main` liegen.

1. Auf `main` pushen oder einen Pull Request öffnen. Beim ersten Lauf legt der Workflow den Branch `gh-pages` an.
2. Settings → Pages → Build and deployment: Source „Deploy from a branch“, Branch `gh-pages`, Ordner `/ (root)`, Save. Nach 1–2 Minuten ist die Vorschau unter `https://ORGANISATION.github.io/REPOSITORY/` erreichbar.

### Merge nur bei bestandener Prüfung

Settings → Branches → „Add classic branch protection rule“ (oder Settings → Rules → Rulesets, gleiche Häkchen):

- Branch name pattern: `main`
- „Require a pull request before merging“
- „Require status checks to pass before merging“, im Suchfeld `pruefen` wählen (erscheint erst, nachdem „Website prüfen“ einmal gelaufen ist).

### Zugang verwalten

Settings → Collaborators and teams: Mitglieder des Orgateams mit Rolle „Write“ (Inhalte ändern, mergen) oder „Admin“ (Einstellungen) hinzufügen.

### Im eigenen Fork testen

1. `main` in den eigenen Fork pushen; im Fork den Actions-Tab öffnen und Workflows erlauben.
2. Einen Test-Branch anlegen, eine Kleinigkeit im Jahrgangsordner ändern, pushen und einen Pull Request **im Fork** öffnen (Base-Repository ist der Fork, Base-Branch `main`).
3. Warten, bis „Website prüfen“ und „Website-Vorschau veröffentlichen“ durchgelaufen sind; dann Pages einschalten wie oben. Der Link steht im Pull Request.
4. Test-Pull-Request schließen; beim nächsten Push auf `main` entfernt „Website-Vorschau veröffentlichen“ den Ordner wieder.

## Übergangsweise: Änderungen aus den PHP-Seiten übernehmen

Solange die Live-Seite noch aus den PHP-Dateien im alten Repository kommt, werden dort weiter Inhalte geändert. `werkzeug/php-uebertragen.py` überträgt diese Seiten nach `content/`:

```bash
python3 werkzeug/php-uebertragen.py PFAD-ZUM-ALTEN-REPOSITORY upstream/master content
```

Vorher im alten Repository `git fetch upstream`. Das Skript überschreibt die Markdown-Dateien (der Seitenkopf bleibt), auch Seiten, die inzwischen für Hugo umgebaut sind (Shortcodes, Bildungszeit aus `data/`). Es bricht ab, solange `content/` nicht committet ist; danach mit `git diff` nur die gewünschten Änderungen behalten. Zum reinen Vergleichen einen anderen Zielordner angeben (z. B. `/tmp/php` statt `content`), dann bleibt `content/` unberührt. Mit `kopieren` als viertem Argument kopiert es fehlende Bilder und PDFs nach `static/`. Benötigt `pandoc` und `beautifulsoup4` mit `lxml`.

Das Script wird nur für die Umstellung von PHP-Version zur Hugo-Version benutz und ist bei erfolgreicher Migration obsolet.

**Sobald die Hugo-Seite live ist, wird das Skript gelöscht.**
