# Konferenz-Website mit Hugo

Der Jahrgang 2027 als Hugo-Projekt. Die Gestaltung (Layout A) ist vorerst ein Platzhalter.
Jeder Jahrgang hat einen eigenen Ordner, benannt nur nach der Jahreszahl (`2027`, `2028`, …). Ältere Jahrgänge werden nicht mehr verändert.
Alle Befehle laufen im Ordner des Jahrgangs; `make` ohne Ziel zeigt die Übersicht.
Was inhaltlich noch geklärt werden muss, steht in `OFFENE-FRAGEN.md`.
Warum etwas so gebaut ist (und welche technischen Entscheidungen noch offen sind), steht in `doku/entscheidungen/` im Hauptverzeichnis des Repositorys.

## Ablauf einer Änderung

1. Branch anlegen, ändern, `make pruefen`.
2. Pull Request auf GitHub öffnen. Dort läuft dieselbe Prüfung, und nach 2–3 Minuten erscheint im Pull Request ein Kommentar mit dem Link zur **Vorschau** (`https://<organisation>.github.io/<repository>/pr-<nummer>/`). Wer prüfen will, braucht nur diesen Link, nichts lokal.
3. Erst wenn die Prüfung grün ist und die Vorschau passt, wird gemergt. Die Vorschau wird danach automatisch entfernt.

Vorschauen gibt es automatisch für Mitglieder des Repositorys; bei Pull Requests von anderen setzt ein Mitglied das Label `vorschau`. Vorschauseiten sind für Suchmaschinen gesperrt.

Außerdem gibt es eine **Beta-Vorschau** mit dem Stand von `main`: Nach jedem Push auf `main` mit bestandener Prüfung liegt sie unter `https://<organisation>.github.io/<repository>/`. Alle Vorschauen zeigen oben auf jeder Seite die Leiste „Beta-Entwicklung – das ist nicht die aktuelle Website der FOSSGIS-Konferenz“ und im Browsertitel „[Beta]“ (`layouts/partials/beta-hinweis.html`, nur beim Bau mit `HUGO_ENVIRONMENT=vorschau`). Die echte Website (`make bauen`) zeigt die Leiste nie.

Die Vorschau muss einmalig eingerichtet werden, siehe „Vorschau einrichten“ am Ende.

## Regel: keine persönlichen Daten in Doku und Code

Namen von Vortragenden, Team und Sponsoren dürfen **auf der Website** stehen (Inhalte unter `content/` und `data/`). In der **Projektdokumentation und im Code** haben persönliche Daten nichts zu suchen: keine echten Namen, E-Mail-Adressen, Telefonnummern, Kontonamen oder Biografie-Auszüge in `LIESMICH.md`, `Makefile`, `werkzeug/`, `layouts/`, `hugo.toml`, den Workflows und `doku/`, auch nicht in Kommentaren oder als Beispiel.

- Beispiele nur mit Platzhaltern: „Vorname Nachname“, „Beispiel GmbH“, `info@beispiel.de`, `+49 30 123456`, pretalx-Code `ABCDEF`.
- Hilfsskripte schreiben ins Repo nur neutrale Angaben. `make fahrplan` zeigt den Beleg (wer, welche Stelle der Biografie) nur im Terminal an und trägt in die Sponsorenseite nur Code und Titel ein.
- `make pruefen` meldet E-Mail-Adressen und Telefonnummern in Doku und Code als Fehler (Ausnahmen: Platzhalter und Adressen unter `fossgis.de`).

## Vorschau

```bash
make vorschau
```

Die Seiten liegen dann unter http://localhost:1313/2027/ und aktualisieren sich beim Speichern. Welche Hinweise erscheinen, hängt vom heutigen Datum ab. Es gibt vier Phasen: `vor` (vor `shop_start`), `shop` (Ticketverkauf bis zum Tag vor der Konferenz), `woche` (von `konferenz_beginn` bis `konferenz_ende`) und `nach`. Zum Testen lässt sich die Phase an die Adresse anhängen: `?phase=vor`, `?phase=shop`, `?phase=woche` oder `?phase=nach`, zum Beispiel http://localhost:1313/2027/anmeldung/?phase=shop.

## Prüfen

```bash
make pruefen          # alles, etwa 5 Sekunden
make pruefen-schnell  # ohne Browser
```

Geprüft werden:

- **Bau:** Hugo baut ohne Warnung.
- **Regeln:** alle Felder in `data/konferenz.yaml` (erlaubte Felder und Pflichtfelder aus `werkzeug/konferenz.schema.json`), Dateinamen, Kopfdaten jeder Seite, Menü ↔ Seiten, Sponsoren ↔ Logos und Profilseiten (auch die Angaben im Seitenkopf), Team und Rahmenprogramm (Pflichtfelder, Tippfehler in Feldnamen, Datumsformat), ungenutzte Datenfelder, feste Jahreszahlen in Vorlagen.
- **Doppelte Angaben:** Werte aus `data/konferenz.yaml` (Daten, Links), die in einem Text noch fest stehen; Konferenzwoche passt zu Beginn und Ende; Jahr in `hugo.toml`, Ordnername und Datumsangaben passen zusammen.
- **Links:** alle internen Links, Sprungmarken und Bilder.
- **Barrierefreiheit:** Alternativtexte, Überschriftenebenen und leere Überschriften, Linktexte, Link „Zum Inhalt“, Titel von Einbettungen, Sprache, Farbkontrast (WCAG AA). Links öffnen keinen neuen Tab; ein `target="_blank"` im Text meldet die Prüfung als Fehler.
- **Handy:** jede Seite bei 320 und 375 px Breite und im Querformat (915 × 412 px), nichts darf seitlich überstehen; der Inhalt muss in der oberen Bildschirmhälfte beginnen; Tippziele mindestens 24 px. Fremde Widgets, Karten und Videos (`<iframe>`, `<video>`, pretalx) stehen in `<div class="einbettung"> … </div>`.
- **Suchmaschinen:** jede Seite hat eine eigene Beschreibung.
- **Hinweise:** wo noch das Vorjahr steht und welche Dateien in `static/` gerade keine Seite benutzt (erlaubt, z. B. eine Bildversion für später).

**Tipp für den Editor:** Die erste Zeile von `data/konferenz.yaml` verweist auf `werkzeug/konferenz.schema.json`. VS Code (mit der Erweiterung „YAML“ von Red Hat) und andere Editoren, die YAML-Schemas kennen, zeigen damit schon beim Schreiben erlaubte Felder, kurze Erklärungen und Tippfehler an. Neue Felder werden dort eingetragen; `make pruefen` liest die erlaubten Felder aus derselben Datei.

`FEHLER` müssen behoben werden, `WARNUNG` sollten, `HINWEIS` dient zur Kontrolle. Benötigt werden `hugo` (Version in `.hugo-version`), Python 3.11 mit `pyyaml` und `pillow` und für Handy und Kontrast Chromium oder Chrome.

Auf GitHub läuft dieselbe Prüfung bei jedem Pull Request (`.github/workflows/website-hugo.yml`, immer für den neuesten Jahrgang).

## Was ändere ich wo?

| Ich will … | Datei | Hinweis |
|---|---|---|
| Datum, Ort, Preise, Ticketstart, Links ändern | `data/konferenz.yaml` | Kommentare in der Datei erklären die Felder; jede Angabe steht nur dort |
| ein Datum, einen Preis oder Link aus `konferenz.yaml` im Text nennen | `content/<seite>.md` | `{{% wert "datum" %}}`, siehe unten |
| eine Frist ändern (Call for Papers, Tagungsband, Drucksachen …) | `data/konferenz.yaml`, Liste `fristen` | im Text steht `{{% frist "name" %}}`, siehe „Fristen“ |
| einen Text ändern | `content/<seite>.md` | normales Markdown |
| eine neue Seite anlegen | `content/<name>.md` oder `content/<bereich>/<name>.md` | Kopf mit `title`, `description`, `nav`, siehe unten |
| einen Menüpunkt hinzufügen oder entfernen | `data/konferenz.yaml`, Liste `menue` | `seite:` ist der Dateiname ohne `.md` |
| eine Seite entfernen | Datei in `content/` löschen | `make pruefen` meldet Links, die dann ins Leere führen |
| eine Seite oder einen ganzen Bereich (z. B. Rahmenprogramm) erst später veröffentlichen | Seitenkopf der Seite bzw. `_index.md` des Bereichs | siehe „Seiten und Bereiche freischalten“ |
| eine FAQ-Frage ändern | `content/faq.md` | siehe unten |
| einen aufklappbaren Eintrag auf einer anderen Seite (z. B. eine Aufgabe auf der Helfen-Seite) | `content/<seite>.md` | `{{< frage "Titel" >}}` … `{{< /frage >}}`, siehe „Aufklappbare Einträge“ |
| Stand, Vorträge oder Stellenangebote eines Sponsors | `content/sponsor/<name>.md`; Vorträge vorschlagen lassen mit `make fahrplan` | siehe „Sponsoren auf der Konferenz“ |
| einen Sponsor hinzufügen | `make sponsor NAME=<name>` legt `content/sponsor/<name>.md` mit allen Feldern an | siehe unten |
| einen Hinweis in der Seitenleiste zeigen (z. B. OpenStreetMap-Schulungen; unten in der Leiste, auf dem Handy nach dem Inhalt) | `data/hinweise.yaml` | ein Eintrag je Hinweis; mit `ausser`/`nur` die Seiten wählen, mit `ab`/`bis` den Zeitraum; abschalten = Eintrag löschen |
| die Jobbörse auf der Startseite zeigen | `content/jobboerse.md` | Zeitraum eintragen und die Zeile `draft: true` löschen; ausblenden: wieder einfügen. `make pruefen` meldet, wenn noch „TT.MM.“ drinsteht |
| nach der Konferenz Aufzeichnungen und Tagungsband zeigen | `data/konferenz.yaml`, unter `links`: `videos`, `videos_tib`, `videos_youtube`, `tagungsband` | erscheint auf der Programmseite automatisch nach `konferenz_ende`; `tagungsband` leer = ohne Tagungsband |
| einen Medienpartner aufnehmen | `content/sponsor/<name>.md` mit `stufe: Medienpartner` | für die bisherigen Partner liegen Dateien bereit (osgeolive, c3voc, tib-av-portal, gogeogo, oreilly); dort die Zeile `draft: true` löschen |
| eine Person im Team | `data/team.yaml`, Foto mit `werkzeug/bild.py` | Felder stehen oben in der Datei |
| einen Termin im Rahmenprogramm oder eine Exkursion hinzufügen, absagen, entfernen | nur `data/rahmenprogramm.yaml` | siehe unten |
| das Aussehen ändern | `assets/css/site.css`, `layouts/` | |

### Seiten und Bereiche freischalten

Die Website wird schrittweise veröffentlicht: Ein Bereich erscheint erst, wenn die Orga ihn freigibt. Es gibt keine Zeitsteuerung; wer freischaltet, baut und veröffentlicht danach (siehe „Veröffentlichen“).

- **Eine Seite** noch nicht zeigen: `draft: true` in den Seitenkopf. Zum Freischalten die Zeile löschen.
- **Einen ganzen Bereich** mit Unterseiten noch nicht zeigen, z. B. das Rahmenprogramm: in `content/rahmenprogramm/_index.md` in den Seitenkopf

  ```yaml
  cascade:
    draft: true   # Bereich noch nicht veröffentlicht; zum Freischalten beide Zeilen löschen
  ```

  Damit fehlen die Übersicht, alle Unterseiten und der Menüpunkt; der Eintrag in `menue` bleibt stehen und erscheint beim Freischalten wieder. Ein Link aus einem Text auf den Bereich wird von `make pruefen` gemeldet; solche Stellen in einen Entwurf (`{{< entwurf >}}`) setzen.
- Datumsfelder wie `publishDate` oder `expiryDate` wirken nicht; `make pruefen` meldet sie.
- Welche Bereiche gerade nicht veröffentlicht sind, zeigt `make pruefen` als Hinweis.

### Neue Seite

```markdown
---
title: "Barrierefreiheit"
description: "Wie barrierefrei die Konferenzorte sind und welche Hilfe es gibt."
nav: standort
---

Text der Seite.
```

- `title` ist die Überschrift der Seite und der Titel im Browser.
- `description` ist der Text, den Suchmaschinen anzeigen: ein Satz, 40 bis 160 Zeichen, auf jeder Seite anders.
- `nav` sagt, welcher Menüpunkt hervorgehoben wird: der `nav`-Wert der Seite, zu der sie gehört (zum Beispiel `programm`, `rahmenprogramm`, `anmeldung`).

### Abschnitte

`##` ist eine Überschrift über mehreren Abschnitten und erscheint immer so, wie sie in der Datei steht; den Seitentitel (`title:`) nicht als `##` wiederholen. `###` beginnt einen Abschnitt, er erscheint links unter „Auf dieser Seite“. `####` ist eine Zwischenüberschrift darin. Eine Sprungmarke für Links schreibt man hinter die Überschrift: `#### Mit dem Auto {#anreise-auto}`. Termine mit Uhrzeit gibt es nur im Rahmenprogramm; sie kommen aus `data/rahmenprogramm.yaml` (siehe unten).

### Rahmenprogramm und Exkursionen

Alles steht in `data/rahmenprogramm.yaml`; daraus entstehen die Übersicht nach Tagen und die Exkursionsseite. Ein Termin:

```yaml
- titel: "Mapathon"
  anker: mapathon                  # für Links: /rahmenprogramm/#mapathon
  termine: ["2027-03-11 17:00"]    # mehrere Termine: ["2027-03-11 09:00", "2027-03-12 17:00"]
  text: |
    Beschreibung in Markdown, auch über mehrere Absätze.
```

- **Exkursion:** zusätzlich `exkursion:` mit `treffpunkt`, `anmeldung` und wahlweise `betreuung`, `dauer`; `kurz:` ist der Text für die Übersicht.
- **Absagen:** `abgesagt: true` ergänzen. Der Termin bleibt mit dem Hinweis „Abgesagt“ sichtbar.
- **Entfernen:** den ganzen Block ab `- titel:` löschen.
- Die Uhrzeit links ersetzt `zeitangabe: "19–22 Uhr"`, wenn sie anders lauten soll.

### Angaben aus konferenz.yaml im Text

Damit ein Datum, ein Preis oder ein Link nur an einer Stelle steht, schreibt man im Text `{{% wert "…" %}}`:

| Schreibweise | ergibt |
|---|---|
| `{{% wert "datum" %}}` | 9.–13. März 2027 |
| `{{% wert "beginn_text" %}}`, `{{% wert "ende_text" %}}` | 09.03.2027, 13.03.2027 |
| `{{% wert "shop_start_text" %}}` | Donnerstag, 07.01.2027 (steht nur der Monat fest: Januar 2027; im Text mit „ab“ davor) |
| `{{% wert "haupttage_text" %}}` | Mittwoch bis Freitag (die Tage mit `haupt: true` in `woche`) |
| `{{% wert "ende_wochentag" %}}`, `{{% wert "ende_kurz" %}}` | Samstag, 13.03. |
| `{{% wert "woche_text" %}}` | Di Workshops, Mi–Fr Konferenz, Sa OSM-Samstag |
| `{{% wert "storno_tage" %}}` | 14 (kostenlos stornieren bis so viele Tage vor Konferenzbeginn) |
| `{{% wert "preis_vor_ort" %}}` | 385 € |
| `{{% wert "jahr" %}}` | 2027 |
| `[Ticketshop]({{% wert "links.shop" %}})` | Link auf den Ticketshop; ebenso `links.pretalx`, `links.fahrplan`, `links.sponsoring_pdf` … |

Ein falscher Name bricht den Bau mit einer Meldung ab. `make pruefen` meldet Stellen, an denen ein solcher Wert noch fest im Text steht.

### Fristen

Termine rund um die Konferenz (Call for Papers, Voting, Tagungsband, Drucksachen, Infos an Teilnehmende …) stehen in `data/konferenz.yaml` unter `fristen:`, je Zeile ein Name und ein Datum:

```yaml
fristen:
  cfp_ende: "2026-11-01"     # Call for Participation schließt
  programm: "2027-01"        # nur der Monat steht fest
```

Im Text schreibt man `{{% frist "cfp_ende" %}}`, das ergibt „1. November 2026“; bei einem Monat ergibt es „Januar 2027“. Auch `shop_start`, `konferenz_beginn` und `konferenz_ende` gehen so.

**Erst der Monat, später der Tag:** Zu Beginn der Planung steht oft nur der Monat fest. Dann `"2027-01"` eintragen und, sobald der Tag feststeht, `"2027-01-12"`. Den Satz im Text so schreiben, dass er für beides passt:

| im Text | nur Monat | mit Tag |
|---|---|---|
| `ab {{% frist "helfen_einfuehrungen" %}}` | ab Januar 2027 | ab 12. Januar 2027 |
| `bis {{% frist "cfp_ende" %}}` | bis November 2026 | bis 1. November 2026 |
| `{{% frist "infos_teilnehmende" "am" %}}` | im März 2027 | am 4. März 2027 |
| `{{% frist "infos_teilnehmende" "Am" %}}` (Satzanfang) | Im März 2027 | Am 4. März 2027 |

Nicht passend sind feste Wörter wie „Anfang“, „Ende“ oder „bis zum“ vor der Frist, weil sie mit einem Tag oder nur einem Monat falsch klingen.

- **Ticketstart:** `shop_start` darf anfangs auch nur der Monat sein. Die Website zeigt dann „Ticketverkauf ab Januar 2027“ und schaltet den Ticketshop erst ein, wenn der Tag eingetragen ist. `make pruefen` warnt, wenn der Monat begonnen hat und der Tag noch fehlt.
- **Frist ändern:** nur das Datum in `data/konferenz.yaml`. Alle Stellen im Text ändern sich mit.
- **Neue Frist:** eine Zeile mit eigenem Namen ergänzen (Kleinbuchstaben und `_`) unter dem passenden Thema und im Text verwenden. Die Fristen sind nach Thema geordnet (Programmkomitee, Call for Participation, Academic Track, Sponsoren, Helfende, Teilnehmende); der Name beginnt mit dem Thema, z. B. `academic_…`, `sponsoren_…`, `helfen_…`.
- **Vergangene Fristen** dürfen stehen bleiben; die Planung beginnt lange vor der Konferenz.
- **Stornofrist:** `storno_tage` (oben in `data/konferenz.yaml`) gibt an, bis wie viele Tage vor Konferenzbeginn Tickets kostenlos stornierbar sind. Das Datum rechnet die Website aus: `{{% frist "storno_ende" %}}` ergibt „23. Februar 2027“.
- `make pruefen` meldet ein falsches Datumsformat, ein Datum, das noch fest im Text steht, und Fristen, die kein Text verwendet.

### FAQ ändern

In `content/faq.md` ist `##` ein Themenbereich und `###` eine Frage. Alles darunter ist die Antwort:

```markdown
## Ticket

### Wird es Tagestickets geben?

Nein.
```

Suche, Aufklappen und „Auf dieser Seite“ entstehen automatisch. Jede Frage hat eine eigene Adresse, zum Beispiel `/faq/#wird-es-tagestickets-geben`.

### Aufklappbare Einträge

Auf anderen Seiten als der FAQ (z. B. die Aufgaben auf der Helfen-Seite) steht jeder aufklappbare Eintrag zwischen `{{< frage "Titel" >}}` und `{{< /frage >}}`. Dazwischen geht jedes Markdown, auch Listen und mehrere Absätze:

```markdown
{{< frage "Beispielaufgabe (freiwillig)" >}}
Kurze Beschreibung der Aufgabe. Dazu gehört:

- erster Punkt
- zweiter Punkt
{{< /frage >}}
```

Jeder Eintrag braucht eine eigene Zeile `{{< /frage >}}`. Die Adresse zum Verlinken entsteht aus dem Titel (`/helfen/#beispielaufgabe-freiwillig`). Bei langen Titeln lieber eine kurze Adresse als zweite Angabe festlegen, sie lässt sich besser weitergeben: `{{< frage "Beispielaufgabe (freiwillig)" "beispiel" >}}`. `make pruefen` meldet ein fehlendes Ende, einen leeren Titel und zwei Einträge mit derselben Adresse.

### Anmeldeseite ändern

Der Text steht in `content/anmeldung/_index.md`. Preise, Leistungen und Extras stehen in `data/konferenz.yaml` (`tickets`, `leistungen`, `extras`) und erscheinen über `{{< preise >}}` und `{{< extras >}}` im Text. Was nur vor dem Verkauf, während des Verkaufs, in der Konferenzwoche oder nach der Konferenz sichtbar sein soll, steht zwischen `{{% phase "vor" %}}` (oder `"shop"`, `"woche"`, `"nach"`) und `{{% /phase %}}`. Für mehrere Phasen alle nennen: `{{% phase "shop" "woche" %}}` (so steht der Ticketshop da, damit er auch während der Konferenz erreichbar bleibt). Ist vor Ort ausgebucht, `vor_ort_ausgebucht: true` setzen.


Worauf man in `data/konferenz.yaml` achten muss (die Kommentare in der Datei erklären jedes Feld, `make pruefen` meldet Fehler mit Zeilennummer):

- **Preise immer als Text** in Anführungszeichen: `"385 €"`, `"0 €"`. Leer oder fehlend erscheint als „–“ (gibt es nicht).
- **`art: regulaer`** hat genau ein Ticket; sein Preis steht oben auf der Anmeldeseite und bei `{{% wert "preis_vor_ort" %}}`. **`art: ermaessigt`** hat höchstens eins. Die Reihenfolge der Tickets bestimmt nur die Reihenfolge in der Tabelle.
- **`vor_ort_frei_waehlbar: true`** statt eines Preises ergibt „0–385 €“, die obere Grenze kommt aus dem regulären Ticket.
- **Links auf eine Stelle der Website** nicht als `[Text](#marke)` schreiben, sondern mit `seite:` und `anker:` (z. B. `seite: anmeldung`, `anker: Kostenfrei`). Dann prüft `make pruefen` das Ziel, und solange die Seite nicht veröffentlicht ist, erscheint der Text ohne Link.
- **Markdown** (`**fett**`, `*kursiv*`, `[Link](https://…)`) geht in allen Texten von `woche`, `tickets`, `leistungen` und `extras`, außer in Texten, die selbst ein Link werden, und im Menü.
- **`woche`:** ein Eintrag pro Tag ab `konferenz_beginn`. `haupt: true` markiert die Konferenztage mit Vorträgen; daraus entstehen die Hervorhebung auf der Startseite und „Mittwoch bis Freitag“ in den Texten. Gleiche `was` hintereinander werden zu „Mi–Fr Konferenz“ zusammengefasst.
- **`extras.wann`** mit Datum („Dienstag, 09.03.“): `make pruefen` meldet, wenn Wochentag oder Konferenzwoche nicht passen.
### Neuer Sponsor

Jeder Sponsor, Medienpartner, Veranstalter und Kooperationspartner hat **genau eine Datei**: `content/sponsor/<name>.md`. Darin steht alles, von der Stufe bis zu den Stellenangeboten.

In jeder Datei stehen **alle Felder schon da**, auch die leeren (`""`). Die Orga trägt nur Werte zwischen die Anführungszeichen ein. Hinter den Feldern steht als Kommentar, was hineingehört.

**Wichtig: vorhandene Zeile ausfüllen, keine neue schreiben.** Steht ein Feld zweimal in der Datei (z. B. `stand: "1"` zusätzlich zu `stand: ""`), bricht der Bau ab; `make pruefen` nennt dann beide Zeilen.

**Regel für leere Felder:** Gibt es eine Angabe nicht (keine Social-Media-Kanäle, kein Stand, keine Stellen, keine Telefonnummer), bleibt `""` einfach stehen. Nichts löschen: Leere Felder erscheinen nicht auf der Website, und beim nächsten Mal sieht man sofort, was man eintragen kann. Wer doch etwas löscht, macht nichts kaputt; `make pruefen` bleibt dann ruhig. Bei Listen mit zwei Feldern (`links`, `social`, `jobs`) müssen beide ausgefüllt oder beide leer sein; für jeden weiteren Eintrag die zwei Zeilen kopieren. Beispiel ohne Social Media und mit zwei Stellen:

```yaml
social:
- name: ""
  url: ""
jobs:
- titel: GIS-Entwickler:in (m/w/d)
  url: https://www.beispiel.de/jobs/gis/
- titel: Werkstudent:in GIS (m/w/d)
  url: https://www.beispiel.de/jobs/werkstudent/
```

1. Logo aufnehmen: `python3 werkzeug/bild.py ~/Downloads/Logo.png --nach static/img/s` (verkleinert und benennt es).
2. Datei anlegen: `make sponsor NAME=beispiel`. Das erzeugt `content/sponsor/beispiel.md` mit allen Feldern; `beispiel` wird die Adresse der Profilseite (`/sponsor/beispiel/`).
3. Werte eintragen, mindestens `title`, `stufe`, `logo`, `weight` und `website`, darunter den Beschreibungstext. So sieht ein ausgefüllter Seitenkopf aus:

   ```yaml
   ---
   title: Beispiel GmbH
   name: Beispiel  # kurzer Name unter dem Logo; leer = title
   stufe: Gold  # Platin, Gold, Silber, Bronze, Medienpartner, Veranstalter oder Kooperation
   logo: img/s/105-beispiel.png
   weight: 45  # Reihenfolge, kleinere Zahl weiter vorn
   nav: sponsoren
   kurz: ""  # ein Satz, der groß unter dem Namen steht
   website: https://www.beispiel.de/
   links:
   - text: Blog
     url: https://www.beispiel.de/blog/
   email: info@beispiel.de
   telefon: +49 30 123456
   adresse:
   - Musterstraße 1
   - 12345 Musterstadt
   social:
   - name: Mastodon
     url: https://mastodon.social/@beispiel
   stand: "12"  # Standnummer in der Firmenausstellung, z. B. "12"
   jobs:  # Stellenangebote vom Sponsor; für jede weitere Stelle die zwei Zeilen kopieren
   - titel: GIS-Entwickler:in (m/w/d)
     url: https://www.beispiel.de/jobs/gis-entwicklung/
   - titel: ""
     url: ""
   vortraege:  # pretalx-Codes; make fahrplan schlägt vor, aktiv: true zeigt den Vortrag
   - code: ABCDEF
     aktiv: true
   ---

   Beschreibung des Unternehmens in Markdown.
   ```

4. `make pruefen` sagt, was noch fehlt oder falsch ist.

Der Sponsor erscheint auf der Startseite (nur das Logo, Größe nach Stufe), in der Seitenleiste (Platin) und auf der Sponsorenseite (Logo, Größe nach Stufe; in der Tabelle „Sponsoren und Aussteller“ mit Standnummer, falls eingetragen). Seine Profilseite zeigt Logo, Stufe, Kontakt und Social-Links im Kasten „Auf einen Blick“ und unten das Blättern zum vorherigen und nächsten Sponsor (Reihenfolge nach `weight`).

**Veranstalter und Kooperationspartner** stehen auf der Startseite direkt nach der Einleitung im Abschnitt „Wer die Konferenz ausrichtet“ als große Logos in zwei Reihen: `stufe: Veranstalter` (FOSSGIS e.V., OpenStreetMap, OSGeo) und `stufe: Kooperation` (Universität, Institute und Partner vor Ort, die die Konferenz mit ausrichten). Der Satz darüber ist `veranstalter` in `data/konferenz.yaml`, die zweite Zeile der Fußzeile jeder Seite `veranstalter_kurz` (die erste Zeile „Eine Konferenz des“ setzt die Website). An diese Zeile hängt die Website die Kooperationspartner selbst an („…, in Kooperation mit Name A und Name B“, Reihenfolge nach `weight`, verlinkt auf `website`); sie stehen also nicht in `veranstalter_kurz`.

**Die Sponsorenseite** (`content/sponsor/_index.md`) richtet sich an Firmen. Sie ist eine normale Textseite. Pakete und Preise stehen nur in der Sponsoringbroschüre (`links.sponsoring_pdf`), nicht auf der Website. Zwei Bausteine:

- `{{< ausstellung >}}`: alle Sponsoren von Platin bis Bronze (Medienpartner, Veranstalter und Kooperationspartner nur mit `stand:`), nach Stufe sortiert (Platin zuerst, innerhalb der Stufe nach Namen), mit Standnummer (falls eingetragen, sonst ein Strich) und Link zur Profilseite.
- `{{< stellen >}}`: alle Stellenangebote (`jobs:`), nach Firmennamen sortiert, nicht nach Stufe. Wer keine Stellen eingetragen hat, erscheint dort nicht; so fällt niemand durch eine leere Zelle auf. Laut Broschüre gibt es einen Stand nur ab Silber; `make pruefen` warnt bei einem Bronze-Sponsor mit Standnummer.
- `{{< sponsorlogos >}}`: die Logos nach Stufe, wie auf der Startseite.

Die Frist für die Standanmeldung ist `stand_anmeldung` unter `fristen:`.

**Ohne eigene Profilseite** (Medienpartner, Veranstalter, Kooperationspartner): Die Datei enthält nur `title`, `stufe`, `logo`, `weight`, `website` und

```yaml
build:
  render: never   # keine eigene Profilseite, das Logo verlinkt direkt auf website
```

**Vorbereitet, aber noch nicht zeigen:** `draft: true` in den Seitenkopf; zum Aufnehmen die Zeile löschen.

`make pruefen` meldet unbekannte Felder, eine falsche Stufe, ein fehlendes Logo, doppelte `weight`, Links ohne `https://` und falsch geformte Listen.

### Sponsoren auf der Konferenz: Stand, Vorträge, Stellenangebote

Auf jeder Sponsorenseite gibt es den Abschnitt „Auf der FOSSGIS“. Er zeigt nur, was die Konferenzorga eingetragen oder bestätigt hat. Alles steht im Seitenkopf von `content/sponsor/<name>.md`.

- **Stand:** bei `stand: ""` die Nummer zwischen die Anführungszeichen schreiben, sobald der Hallenplan steht.
- **Stellenangebote:** vom Sponsor geliefert, unter `jobs:` bei `titel` und `url` eintragen; für jede weitere Stelle die zwei Zeilen kopieren. Die Website holt nichts selbst.
- **Vorträge:** werden über den pretalx-Code zugeordnet (der Teil hinter `/talk/` im Link, z. B. `ABCDEF`). Titel, Tag, Uhrzeit und Raum kommen aus dem Fahrplan.

Vorträge finden, bestätigen, aktuell halten:

1. `make fahrplan` (braucht Internet). Das Skript lädt den öffentlichen Fahrplan aus pretalx nach `data/fahrplan.json` und sucht für jeden Sponsor Vorträge, bei denen der Firmenname in der Biografie einer vortragenden Person steht. Neue Treffer trägt es im Seitenkopf der Sponsorenseite ein, immer **ausgeschaltet**, mit Titel und Beleg als Kommentar:

   ```yaml
   vortraege:
   - code: ABCDEF
     aktiv: false  # Vorschlag: Titel des Vortrags – Vorname Nachname: …arbeitet bei der Beispiel GmbH…
   ```

2. Jeden Vorschlag prüfen. Passt er, `aktiv: true` setzen; sonst `aktiv: false` stehen lassen. Er wird dann nicht noch einmal vorgeschlagen. Achtung: Der Beleg kann auch einen früheren Arbeitgeber nennen („davor war sie bei …“).
3. Fehlt ein Vortrag, den Code selbst ergänzen (`- code: …` mit `aktiv: true`).
4. Vor dem Veröffentlichen und nach Fahrplanänderungen `make fahrplan` erneut laufen lassen. Zeiten und Räume sind dann aktuell. `make pruefen` warnt, wenn ein aktiver Code nicht mehr im Fahrplan steht.

`make fahrplan-ansehen` zeigt die Vorschläge nur an und ändert keine Datei. Veranstalter und Kooperationspartner bekommen keine Vorschläge.

## Einheitliches Schriftbild

Schriftgrößen, Farben und Schnitte sind auf der ganzen Website gleich. Sie stehen nur in `assets/css/site.css`:

| Stufe | Größe | wofür |
|---|---|---|
| `--text-xxxl` | 36 px | Seitentitel |
| `--text-xxl` | 24 px | Abschnitt (`##`), Schrittnummer |
| `--text-xl` | 20 px | Unterabschnitt (`###`), hervorgehobene Kennzahl |
| `--text-l` | 18 px | Termin im Rahmenprogramm, Preis |
| `--text-m` | 17 px | Fließtext, Links, Menü, Zeitangaben |
| `--text-s` | 15 px | grauer Nebentext: Hinweise, Erläuterungen, Fußzeile |
| `--text-xs` | 13 px | Beschriftungen, Großbuchstaben-Labels |

- Farben: Text dunkelgrau (`--ink`), Nebentext grau (`--stone`), Ankerpunkte orange (`--orange-text`, immer fett): Zeitangaben, aktiver Menüpunkt, Schrittnummern, Häkchen. Hinweis-Boxen aus `data/hinweise.yaml` sind grün (`--hinweis-flaeche`, `--hinweis-text`); diese Farben nur dort verwenden.
- Im Text nur `**fett**` und `*kursiv*` aus Markdown, keine eigenen Farben, Größen oder `style="…"`.
- `make pruefen` meldet jeden Wert außerhalb dieser Skala, in `site.css` und auf den fertigen Seiten. Welche Kombinationen gerade vorkommen, zeigt `python3 werkzeug/pruefen.py --stile`.

## Bilder

Bilder liegen in `static/`. Regeln (geprüft von `make pruefen`):

| Ordner | längste Seite | Dateigröße |
|---|---|---|
| `static/team/img/` | 600 px | höchstens 300 KB |
| `static/img/s/` (Sponsorenlogos) | 1200 px | höchstens 300 KB |
| alles andere | 2000 px | höchstens 300 KB |

Breite und Höhe trägt die Website selbst ins HTML ein (`layouts/partials/bildmasse.html`), damit die Seite beim Laden nicht springt; Bilder weiter unten laden erst beim Hinscrollen.

Dateinamen: nur Kleinbuchstaben, Ziffern und Bindestriche, zum Beispiel `vorname-nachname.jpg`. Fotos als JPEG, Logos und Grafiken mit Schrift als PNG.

Niemand muss Bilder von Hand bearbeiten:

```bash
python3 werkzeug/bild.py ~/Downloads/Foto\ Max.JPG --nach static/team/img   # neues Bild aufnehmen
make bilder                                                               # alle Bilder in static/ anpassen
```

Das Skript verkleinert, komprimiert, entfernt Metadaten (Kamera, GPS-Ort), korrigiert die Drehung, benennt nach den Regeln und passt dabei alle Verweise an. `--probe` zeigt nur, was es tun würde.

## Neues Jahr

Der alte Jahrgang bleibt, wie er ist. Der neue entsteht als Kopie:

1. `cp -r 2027 2028` (ohne `public/` und `resources/`), danach nur noch in `2028` arbeiten.
2. `hugo.toml`: in `baseURL` die Jahreszahl ändern.
3. `data/konferenz.yaml` von oben nach unten durchgehen: Ort, Adresse, Logo, Foto, Ticketstart, Konferenzbeginn und -ende, Fristen, Beschreibung, Woche, Preise, Extras, Menü, Veranstalter und Kooperationspartner (Dateien in `content/sponsor/`, Satz `veranstalter`), alle Links (pretix, pretalx, Videos, Sponsoring-PDF), Veranstalter. Jahr und Datumstexte rechnet die Website selbst aus. Feste Adressen, die sich selten ändern (Impressum, Liste aller Konferenzen, Skript des Ticketshops), stehen unter `[params]` in `hugo.toml`.
4. `data/rahmenprogramm.yaml` und `data/team.yaml` neu füllen.
5. `content/sponsor/` und `static/img/s/` leeren und neu befüllen (je Sponsor eine Datei).
6. Texte in `content/` überarbeiten. `make pruefen` zeigt unter `vorjahr`, in welchen Dateien noch das alte Jahr steht, und meldet, wenn Ordner, `baseURL` und Datumsangaben nicht zusammenpassen.
7. `make pruefen` ohne Fehler, Pull Request, Vorschau ansehen.

GitHub prüft automatisch immer den neuesten Jahrgangsordner.

## Hugo-Version

Hugo hat keine Langzeitversion (LTS). Das Projekt nutzt die zu Beginn eines Jahrgangs aktuelle Version, festgelegt in `.hugo-version`; GitHub installiert genau diese, und `make pruefen` warnt, wenn lokal eine andere läuft. Während des Jahres wird nur aktualisiert, wenn es nötig ist, und dann als eigener Pull Request: Nummer in `.hugo-version` ändern, `make pruefen`, Vorschau ansehen.

Installation, ohne das Ubuntu-Paket zu ändern:

```bash
make hugo-installieren   # lädt die Version aus .hugo-version nach ~/.local/bin
hash -r                  # damit ein schon offenes Terminal das neue Hugo findet
make hugo-version        # zeigt, ob die richtige Version gefunden wird
```

`make vorschau` und `make bauen` brechen mit einer Erklärung ab, wenn die falsche Version gefunden wird. Wer `hugo` direkt aufruft, erkennt eine zu alte Version an der Warnung „Module "project" is not compatible with this Hugo version“.
## Veröffentlichen

```bash
make bauen
```

Gebaut und veröffentlicht wird, wenn sich etwas geändert hat, zum Beispiel nachdem ein Bereich freigeschaltet wurde; es gibt keine zeitgesteuerte Veröffentlichung. Entwürfe (`draft: true`) nimmt `make bauen` nie mit.

Der Ordner `public/` ist die fertige Website. Seinen Inhalt legt man so auf den Server, wie heute der Ordner `2027/` liegt. PHP wird dafür nicht gebraucht. `public/` wird bei jedem Bau neu erzeugt und nicht eingecheckt.

Für Adressen, die es nicht gibt, liegt `404.html` im Ordner. Der Webserver muss einmalig so eingestellt sein, dass er sie bei Fehler 404 zeigt (bei Apache z. B. `ErrorDocument 404 /2027/404.html` mit der jeweiligen Jahreszahl).

## Übergangsweise: Änderungen aus den PHP-Seiten übernehmen

Solange `fossgis-konferenz.de/2027/` noch aus den PHP-Dateien in `2027/` kommt, ändern andere dort weiter Inhalte. `werkzeug/php-uebertragen.py` überträgt diese Seiten nach `content/`. Es überschreibt die Markdown-Dateien und damit alles, was seitdem in Hugo daran geändert wurde; vorher committen und danach mit `git diff` nur die gewünschten Änderungen behalten. Benötigt `pandoc` und `beautifulsoup4` mit `lxml`.

**Sobald die Hugo-Seite live ist, wird das Skript gelöscht.**

## Vorschau einrichten

Die Vorschau besteht aus drei Workflows in `.github/workflows/`: `website-hugo.yml` prüft und baut, `website-vorschau.yml` veröffentlicht in den Branch `gh-pages` (Stand von `main` im Wurzelverzeichnis, Pull Requests in `pr-<nummer>/`) und schreibt den Link in den Pull Request, `website-vorschau-aufraeumen.yml` löscht die Vorschau nach dem Schließen. Die beiden letzten startet GitHub nur, wenn sie auf dem **Standard-Branch** des Repositorys liegen.

Einmalig, mit Admin-Rechten im Repository:

1. Die Workflows müssen auf dem Standard-Branch `main` liegen.
2. Auf `main` pushen oder einen Pull Request öffnen. Beim ersten Lauf legt der Workflow den Branch `gh-pages` selbst an; die Vorschau ist aber erst nach Schritt 3 erreichbar.
3. Settings → Pages → Build and deployment: Source „Deploy from a branch“, Branch `gh-pages`, Ordner `/ (root)`, Save. Nach 1–2 Minuten ist die Vorschau erreichbar.

### Im eigenen Fork testen

So lässt sich alles ausprobieren, ohne das Hauptrepository anzufassen. Die Vorschau liegt dann unter `https://<github-name>.github.io/<repository>/pr-<nummer>/`.

1. Branch mit den Workflows in den Fork pushen, z. B. `hugo-umstellung`.
2. Im Fork: Settings → General → Default branch → auf `hugo-umstellung` umstellen (nur für den Test).
3. Im Fork: Actions-Tab öffnen; falls GitHub fragt, Workflows erlauben.
4. Einen Test-Branch von `hugo-umstellung` anlegen, eine Kleinigkeit im Jahrgangsordner (z. B. `2027/`) ändern, pushen und einen Pull Request **im Fork** öffnen: Base-Repository ist der Fork, Base-Branch `hugo-umstellung` (nicht das Hauptrepository).
5. Warten, bis „Website prüfen“ und „Website-Vorschau veröffentlichen“ durchgelaufen sind (Actions-Tab). Danach gibt es den Branch `gh-pages`.
6. Pages einschalten wie oben in Schritt 3. Der Kommentar im Pull Request enthält den Link.
7. Test-Pull-Request schließen: „Website-Vorschau aufräumen“ entfernt den Ordner `pr-<nummer>` aus `gh-pages`.
8. Default branch wieder auf `main` stellen.

### Merge nur bei bestandener Prüfung (Branch-Schutz)

Settings → Branches → „Add classic branch protection rule“ (oder Settings → Rules → Rulesets → „New branch ruleset“, gleiche Häkchen):

- Branch name pattern: `main`
- „Require a pull request before merging“
- „Require status checks to pass before merging“, im Suchfeld `pruefen` wählen. Der Check erscheint dort erst, nachdem „Website prüfen“ einmal im Repository gelaufen ist.
- Save changes. Danach ist der Merge-Knopf gesperrt, solange die Prüfung rot ist.
