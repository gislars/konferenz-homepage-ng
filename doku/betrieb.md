# Betrieb

Für alle, die das Repository betreuen (Admin-Rechte auf GitHub). Befehle laufen im Jahrgangsordner.

## Website bauen

`make bauen` legt die fertige Website ohne Entwürfe nach `public/`. Wie sie auf den Server kommt, ist noch offen und wird ergänzt, sobald es geklärt ist.

## Neuer Jahrgang

Im Hauptverzeichnis des Repositorys; der alte Jahrgang bleibt, wie er ist.

1. `cp -r 2027 2028 && rm -rf 2028/public 2028/resources 2028/zwischenspeicher`, dann in `2028` weiterarbeiten.
2. `hugo.toml`: Jahreszahl in `baseURL` ändern.
3. `data/konferenz.yaml` von oben nach unten durchgehen (Ort, Logo, Foto, Daten, Fristen, Woche, Preise, Menü, Links). Nach neuen Koordinaten unter `ort` einmal `make bildungszeit-karte` aufrufen, damit der Kompass auf der Bildungszeit-Karte am neuen Ort steht.
4. `rahmenprogramm.yaml`, `team.yaml`, `hinweise.yaml` neu füllen; in `bildungszeit.yaml` `status` und `bescheid` leeren, alte Bescheide aus `static/data/` löschen. `frist_wochen` bleibt; einmal mit der amtlichen Länderübersicht vergleichen (Link oben in der Datei), ebenso die Zahl der Tage im Text der Bildungszeit-Seite.
5. In `content/sponsor/` alle Dateien außer `_index.md` und die Logos in `static/img/s/` löschen; Veranstalter wieder anlegen.
6. Texte überarbeiten; `make pruefen` zeigt unter `vorjahr`, wo noch das alte Jahr steht.

GitHub prüft immer den neuesten Jahrgangsordner.

## Hugo-Version

Steht in `.hugo-version`; GitHub nutzt genau diese. Aktualisieren als eigener Pull Request: Nummer ändern, `make hugo-installieren`, `hash -r`, `make pruefen`.

## Beta-Vorschau auf GitHub

`website-hugo.yml` prüft jeden Pull Request und jeden Push auf `main`. `website-vorschau.yml` veröffentlicht nach `gh-pages` (`main` im Wurzelverzeichnis, Pull Requests in `pr-NUMMER/`) und räumt alte Vorschauen auf. Bei Pull Requests aus einem Fork entsteht die Vorschau erst mit dem Label `vorschau`.

Einmalig einrichten:

1. Settings → Pages: „Deploy from a branch“, `gh-pages`, `/ (root)`.
2. Settings → Rules → Rulesets, neu für `main`: „Restrict deletions“, „Require a pull request before merging“, „Require status checks to pass“ mit `pruefen`, „Block force pushes“.
3. Settings → Collaborators and teams: Orgateam mit „Write“, Betreuende mit „Admin“.
