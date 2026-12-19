# Referenz zum Nachschlagen

Ergänzt die [LIESMICH](LIESMICH.md): alle Bausteine, Felder und Regeln im Detail. Für Einrichtung und Betrieb siehe [doku/betrieb.md](../doku/betrieb.md), für Änderungen an Aussehen und Werkzeugen [CONTRIBUTING.md](../CONTRIBUTING.md).

## Werte im Text

Damit eine Angabe nur in `data/konferenz.yaml` steht, schreibt man im Text `{{% wert "…" %}}`. Ein falscher Name bricht den Bau mit einer Meldung ab; `make pruefen` meldet Werte, die noch fest im Text stehen.

| Schreibweise | ergibt |
|---|---|
| `{{% wert "datum" %}}` | 9.–13. März 2027 |
| `{{% wert "beginn_text" %}}`, `{{% wert "ende_text" %}}` | 09.03.2027, 13.03.2027 |
| `{{% wert "shop_start_text" %}}` | Donnerstag, 07.01.2027 (steht nur der Monat fest: Januar 2027; im Text mit „ab“ davor) |
| `{{% wert "haupttage_text" %}}` | Mittwoch bis Freitag (die Tage mit `haupt: true` in `woche`) |
| `{{% wert "ende_wochentag" %}}` | Samstag |
| `{{% wert "ende_kurz" %}}` | 13.03. |
| `{{% wert "woche_text" %}}` | Di Workshops, Mi–Fr Konferenz, Sa OSM-Samstag |
| `{{% wert "storno_tage" %}}` | 14 (kostenlos stornieren bis so viele Tage vor Konferenzbeginn) |
| `{{% wert "preis_vor_ort" %}}` | 385 € |
| `{{% wert "jahr" %}}` | 2027 |
| `[Ticketshop]({{% wert "links.shop" %}})` | Link auf den Ticketshop; ebenso `links.pretalx`, `links.sponsoring_pdf` … |

## Fristen im Text

`{{% frist "name" %}}` kennt alle Namen unter `fristen:` sowie `shop_start`, `konferenz_beginn`, `konferenz_ende` und `storno_ende` (berechnet aus `storno_tage`).

| im Text | nur Monat | mit Tag |
|---|---|---|
| `ab {{% frist "helfen_einfuehrungen" %}}` | ab Januar 2027 | ab 12. Januar 2027 |
| `bis {{% frist "cfp_ende" %}}` | bis November 2026 | bis 1. November 2026 |
| `{{% frist "infos_teilnehmende" "am" %}}` | im März 2027 | am 4. März 2027 |
| `{{% frist "infos_teilnehmende" "Am" %}}` (Satzanfang) | Im März 2027 | Am 4. März 2027 |

- Keine festen Wörter wie „Anfang“, „Ende“ oder „bis zum“ davor; sie klingen mit Tag oder Monat falsch.
- Die Fristen sind nach Thema geordnet (Programmkomitee, Call for Participation, Academic Track, Sponsoren, Helfende, Teilnehmende). Vergangene Fristen dürfen stehen bleiben.
- `make pruefen` meldet falsche Datumsformate, Daten, die fest im Text stehen, und Fristen, die kein Text verwendet. Hat der Monat von `shop_start` begonnen und fehlt der Tag noch, warnt es.

## Phasen

Was die Website zeigt, hängt vom Datum ab. Es gibt vier Phasen: `vor` (vor `shop_start`), `shop` (Ticketverkauf bis zum Tag vor der Konferenz), `woche` (von `konferenz_beginn` bis `konferenz_ende`) und `nach`.

- Im Text: `{{% phase "shop" %}} … {{% /phase %}}`, für mehrere Phasen `{{% phase "shop" "woche" %}}`.
- Zum Testen die Phase an die Adresse hängen: `http://localhost:1313/2027/anmeldung/?phase=shop`.

## Worauf man in `data/konferenz.yaml` achten muss

Die Kommentare in der Datei erklären jedes Feld; `make pruefen` meldet Fehler mit Zeilennummer. Die erlaubten Felder stehen in `werkzeug/konferenz.schema.json`.

- **Preise:** leer oder fehlend erscheint als „–“ (gibt es nicht); `"0 €"` ist kostenlos.
- **`art: regulaer`** hat genau ein Ticket; sein Preis steht oben auf der Anmeldeseite und bei `{{% wert "preis_vor_ort" %}}`. **`art: ermaessigt`** hat höchstens eins.
- **`vor_ort_frei_waehlbar: true`** statt eines Preises ergibt „0–385 €“; die obere Grenze kommt aus dem regulären Ticket.
- **Links auf eine Stelle der Website** mit `seite:` und `anker:` statt `[Text](#marke)`. Dann prüft `make pruefen` das Ziel, und solange die Seite nicht veröffentlicht ist, erscheint der Text ohne Link.
- **Markdown** geht in allen Texten von `woche`, `tickets`, `leistungen` und `extras`, außer in Texten, die selbst ein Link werden, und im Menü.
- **`woche`:** ein Eintrag pro Tag ab `konferenz_beginn`; `haupt: true` markiert die Tage mit Vorträgen. Gleiche `was` hintereinander werden zu „Mi–Fr Konferenz“ zusammengefasst.
- **`extras.wann`** mit Datum („Dienstag, 09.03.“): `make pruefen` meldet, wenn Wochentag oder Konferenzwoche nicht passen.

**Tipp:** VS Code mit der Erweiterung „YAML“ (und andere Editoren mit YAML-Schemas) zeigt dank der ersten Zeile von `konferenz.yaml` schon beim Schreiben erlaubte Felder und Tippfehler an.

## Seitenkopf und Überschriften

Grundregeln (`title`, `description`, `nav`, `###`, `####`): [Aufgaben, Neue Seite](AUFGABEN.md#neue-seite). Ergänzend:

- `##` steht über mehreren Abschnitten und erscheint so, wie es in der Datei steht. Gibt es nur ein `##`, zeigt „Auf dieser Seite“ die `###`-Abschnitte, sonst die `##`.
- Eigene Sprungmarke: `#### Mit dem Auto {#anreise-auto}`.
- Datumsfelder wie `publishDate` oder `expiryDate` wirken nicht; freigeschaltet wird nur von Hand (`draft`).

## Sponsoren

Jeder Sponsor, Medienpartner, Veranstalter und Kooperationspartner ist genau eine Datei `content/sponsor/KURZNAME.md`. Die Felder erklärt `archetypes/sponsor.md`.

- **Stufen:** `Platin`, `Gold`, `Silber`, `Bronze`, `Medienpartner`, `Veranstalter`, `Kooperation`.
- **Listen mit zwei Feldern** (`links`, `social`, `jobs`): beide ausfüllen oder beide leer lassen; für jeden weiteren Eintrag die zwei Zeilen kopieren.
- **Wo ein Sponsor erscheint:** Startseite (Logo, Größe nach Stufe), Seitenleiste (nur Platin), Sponsorenseite (Logo; in der Tabelle mit Standnummer). Die Profilseite zeigt Logo, Stufe, Kontakt, „Auf der FOSSGIS“ (Stand, Vorträge, Stellen) und das Blättern nach `weight`.
- **Veranstalter und Kooperationspartner** stehen auf der Startseite direkt nach der Einleitung („Wer die Konferenz ausrichtet“). Der Satz darüber ist `veranstalter` in `data/konferenz.yaml`, die Fußzeile `veranstalter_kurz`; die Kooperationspartner hängt die Website selbst an.
- **Ohne eigene Profilseite** (meist Medienpartner, Veranstalter, Kooperationspartner): `build: render: never`, siehe [Aufgaben](AUFGABEN.md#medienpartner-veranstalter-oder-kooperationspartner-aufnehmen).

**Die Sponsorenseite** (`content/sponsor/_index.md`, Adresse `/sponsoren/`) richtet sich an Firmen; Pakete und Preise stehen nur in der Broschüre (`links.sponsoring_pdf`). Drei Bausteine:

- `{{< ausstellung >}}`: alle Sponsoren von Platin bis Bronze (andere Stufen nur mit `stand:`), nach Stufe, mit Standnummer und Link zur Profilseite. Laut Broschüre gibt es einen Stand nur ab Silber; `make pruefen` warnt bei Bronze mit Standnummer.
- `{{< stellen >}}`: alle Stellenangebote, nach Firmennamen.
- `{{< sponsorlogos >}}`: die Logos nach Stufe, wie auf der Startseite.

`make pruefen` meldet unbekannte Felder, eine falsche Stufe, ein fehlendes Logo, doppelte `weight`, Links ohne `https://`, falsch geformte Listen und aktive Vorträge, die nicht mehr im Fahrplan stehen.

## Bilder

Bilder liegen in `static/`. Regeln (geprüft von `make pruefen`):

| Ordner | längste Seite | Dateigröße |
|---|---|---|
| `static/team/img/` | 600 px | 300 KB |
| `static/img/s/` (Sponsorenlogos) | 1200 px | 300 KB |
| alles andere | 2000 px | 300 KB |

Darüber warnt `make pruefen`; ein Fehler ist es ab 1000 KB oder doppelter Seitenlänge.

Dateinamen nur mit Kleinbuchstaben, Ziffern und Bindestrichen. Fotos als JPEG, Logos und Grafiken mit Schrift als PNG. `werkzeug/bild.py` erledigt das alles; `--probe` zeigt nur, was es tun würde. Breite und Höhe trägt die Website selbst ins HTML ein.

## Was `make pruefen` prüft

- **Bau:** Hugo baut ohne Warnung; die Hugo-Version passt zu `.hugo-version`.
- **Regeln:** Felder in `data/` und im Seitenkopf (Pflichtfelder, Tippfehler, Datumsformat), doppelte Felder, Dateinamen, Menü und Seiten, Sponsoren mit Logo und Profilseite, Fristen, Freischalten nur von Hand.
- **Doppelte Angaben:** Werte aus `konferenz.yaml`, die noch fest im Text stehen; Jahr in `hugo.toml`, Ordnername und Datumsangaben passen zusammen.
- **Links:** alle internen Links, Sprungmarken und Bilder; kein `target="_blank"`.
- **Barrierefreiheit:** Alternativtexte, Überschriftenebenen, Linktexte, Link „Zum Inhalt“, Titel von Einbettungen, Sprache.
- **Mit Chromium zusätzlich:** jede Seite bei 320 und 375 px Breite und im Querformat (nichts steht seitlich über, Inhalt beginnt oben), Farbkontrast (WCAG AA), Tippziele mindestens 24 px, Schriftgrößen und Farben auf den fertigen Seiten.
- **Hinweise:** wo noch das Vorjahr steht, offene Entwürfe, unbenutzte Dateien in `static/`.

Fremde Widgets, Karten und Videos stehen in `<div class="einbettung"> … </div>`, sonst verbreitern sie die Seite.
