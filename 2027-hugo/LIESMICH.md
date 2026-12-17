# Hugo-Ausschnitt der Konferenz-Website

Das ist ein Probeaufbau von Layout A, kein Ersatz für die PHP-Seiten. Er zeigt, wie Inhalte und Veröffentlichung ohne PHP aussehen.

## Vorschau

```bash
cd 2027-hugo
hugo server --baseURL http://localhost:1313/2027/ --appendPort=false
```

Die Seiten liegen dann unter http://localhost:1313/2027/. Oben lässt sich der Zeitpunkt umschalten. Ohne `?phase=` gilt das heutige Datum: vor dem 7. Januar 2027, zwischen dem 7. Januar und dem 13. März 2027, oder danach.

## Veröffentlichen

```bash
hugo
```

Der Ordner `public/` ist die fertige Website. Seinen Inhalt legt man so auf den Server, wie heute der Ordner `2027/` liegt. PHP wird dafür nicht gebraucht. `public/` wird bei jedem Bau neu erzeugt und nicht eingecheckt.

## Was man anfasst

| Änderung | Datei |
|---|---|
| Jahr, Ort, Daten, Preise, Woche, Menü, Links | `data/konferenz.yaml` |
| Sponsor, Logo, Stufe | `data/sponsoren.yaml` und das Logo nach `static/img/s/` |
| Team | `assets/team.csv`, Fotos nach `static/team/img/` |
| Begrüßungstext | `content/_index.md` |
| FAQ und die übrigen Textseiten | `content/*.md` |
| Aussehen | `layouts/` und `assets/css/site.css` |

### FAQ ändern

In `content/faq.md` ist `##` ein Themenbereich und `###` eine Frage. Alles darunter ist die Antwort:

```markdown
## Ticket

### Wird es Tagestickets geben?

Nein.
```

Suche, Aufklappen und „Auf dieser Seite“ entstehen automatisch. Jede Frage hat eine eigene Adresse, zum Beispiel `/faq/#wird-es-tagestickets-geben`.

### Anmeldeseite ändern

Der Text steht in `content/anmeldung/_index.md`. Preise, Leistungen und Extras stehen in `data/konferenz.yaml` (`tickets`, `leistungen`, `extras`) und erscheinen über `{{< preise >}}` und `{{< extras >}}` im Text. Was nur vor dem Verkauf, während des Verkaufs oder nach der Konferenz sichtbar sein soll, steht zwischen `{{% phase "vor" %}}` (oder `"shop"`, `"nach"`) und `{{% /phase %}}`. Ist vor Ort ausgebucht, `vor_ort_ausgebucht: true` setzen.

### Neuer Sponsor

Ein neuer Sponsor ist ein Eintrag in `data/sponsoren.yaml`. Die Profilseite liegt in `content/sponsor/`. Der Sponsor erscheint auf der Startseite, in der Seitenleiste (Platin) und auf der Sponsorenseite.

## Seiten aus dem PHP-Jahrgang übernehmen

`werkzeug/php-uebertragen.py` überträgt die PHP-Seiten von `2027/` nach `content/` (nicht FAQ, Anmeldung, Startseite, Team). Es überschreibt die betroffenen Markdown-Dateien, nur die Kopfdaten bleiben. Vorher committen und danach mit `git diff` prüfen:

```bash
python3 2027-hugo/werkzeug/php-uebertragen.py "$PWD" upstream/master 2027-hugo/content kopieren
```

Benötigt `pandoc` und das Python-Paket `beautifulsoup4` mit `lxml`.
