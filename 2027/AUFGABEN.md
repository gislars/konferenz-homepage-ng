# Aufgaben: so geht's

Schritt-für-Schritt-Anleitungen für die Pflege der Konferenz-Website, jeweils mit Beispiel. Den Überblick („Was ändere ich wo?“), den Ablauf mit Pull Request und das Glossar enthält die [LIESMICH](LIESMICH.md); alle Bausteine und Felder im Detail die [Referenz](REFERENZ.md). In Befehlen und Dateinamen sind Wörter in Großbuchstaben Platzhalter, die man durch den passenden Wert ersetzt, z. B. `content/sponsor/KURZNAME.md` → `content/sponsor/beispiel.md`.

## Text ändern, verlinken, Bild einfügen

Texte sind Markdown: `**fett**`, `*kursiv*`, Listen mit `-`. Keine eigenen Farben oder Schriftgrößen.

- **Link auf eine andere Seite:** `[Anmeldung](/anmeldung/)`, ohne Jahreszahl; die Website ergänzt sie. Auf einen Abschnitt: `[Extras](/anmeldung/#Extras)`. Die Sponsorenseite heißt `/sponsoren/`.
- **Link nach außen:** `[Ticketshop](https://…)`. Links öffnen keinen neuen Tab.
- **Bild:** erst [hinzufügen](#bild-hinzufügen), dann `![Was auf dem Bild zu sehen ist](/programm/img/beispiel.png)`. Der Text in den eckigen Klammern ist Pflicht; er wird vorgelesen.
- **Überschriften:** `###` beginnt einen Abschnitt und erscheint unter „Auf dieser Seite“, `####` ist eine Zwischenüberschrift. Den Seitentitel nicht wiederholen.

```markdown
### Anreise

Mit der Bahn bis Heidelberg Hbf, weiter mit der **Straßenbahn**.
Alles zu Preisen steht auf der [Anmeldeseite](/anmeldung/#Extras),
das Programm im [Fahrplan](https://pretalx.com/…).

![Lageplan mit den Hörsälen und dem Foyer](/programm/img/beispiel.png)
```

## FAQ-Frage ergänzen

In `content/faq.md` ist `##` ein Themenbereich und `###` eine Frage; alles darunter ist die Antwort:

```markdown
## Ticket

### Gibt es Tagestickets?

Nein.
```

Suche, Aufklappen und eine eigene Adresse je Frage (`/faq/#gibt-es-tagestickets`) entstehen automatisch. Antworten kurz halten und auf die Fachseite verlinken.

## Frist eintragen oder ändern

Termine wie Call for Papers, Tagungsband oder Drucksachen stehen in `data/konferenz.yaml` unter `fristen:`, im Text steht nur der Name:

```yaml
fristen:
  cfp_ende: "2026-11-01"                    # Tag steht fest
  programm_veroeffentlichung: "2027-01"     # nur der Monat steht fest
```

Im Text: `bis {{% frist "cfp_ende" %}}` ergibt „bis 1. November 2026“, bei nur einem Monat „bis November 2026“. Für „am“/„im“: `{{% frist "programm_veroeffentlichung" "am" %}}`.

- **Ändern:** nur das Datum in `konferenz.yaml`; alle Stellen im Text ändern sich mit.
- **Später den Tag eintragen:** `"2027-01"` durch `"2027-01-12"` ersetzen.
- **Neue Frist:** Zeile unter dem passenden Thema ergänzen, Name kurz, klein, mit `_`, ähnlich wie die Namen daneben.

Alle Schreibweisen: [Fristen im Text](REFERENZ.md#fristen-im-text).

## Sponsor aufnehmen

1. Logo hinzufügen: `python3 werkzeug/bild.py ~/Downloads/Logo.png --nach static/img/s`
2. Datei anlegen: `make sponsor NAME=beispiel`. Das erzeugt `content/sponsor/beispiel.md` mit allen Feldern; die Profilseite heißt dann `/sponsor/beispiel/`.
3. Im Seitenkopf (der Block zwischen den beiden `---` am Anfang) mindestens `title`, `stufe`, `logo`, `weight` und `website` ausfüllen, darunter den Beschreibungstext. Die Kommentare in der Datei sagen, was wohin gehört.
4. `make pruefen`.

```bash
python3 werkzeug/bild.py ~/Downloads/Logo.png --nach static/img/s
make sponsor NAME=beispiel
```

Im Seitenkopf von `content/sponsor/beispiel.md` dann zum Beispiel:

```yaml
title: "Beispiel GmbH"
stufe: Gold  # Platin, Gold, Silber, Bronze, …
logo: img/s/105-beispiel.png
weight: 40  # Reihenfolge, kleinere Zahl weiter vorn
website: https://www.beispiel.de/
```

**Vorhandene Zeilen ausfüllen, keine neuen schreiben.** Steht ein Feld doppelt, bricht der Bau ab. Leere Felder (`""`) einfach stehen lassen; sie erscheinen nicht.

## Medienpartner, Veranstalter oder Kooperationspartner aufnehmen

Diese erscheinen meist nur als Logo, das direkt auf ihre Website verlinkt, ohne eigene Profilseite. Dafür reicht eine kurze Datei:

1. Logo hinzufügen: `python3 werkzeug/bild.py ~/Downloads/Logo.png --nach static/img/s`
2. Datei `content/sponsor/KURZNAME.md` mit diesem Inhalt anlegen und die Werte ersetzen:

   ```yaml
   ---
   title: Beispiel-Medienpartner
   stufe: Medienpartner          # oder Veranstalter, Kooperation
   logo: img/s/510-beispiel.png
   weight: 250                   # Reihenfolge, kleinere Zahl weiter vorn
   website: https://www.beispiel.de/
   build:
     render: never               # keine eigene Profilseite, das Logo verlinkt auf website
   ---
   ```

3. `make pruefen`.

Soll ein Partner doch eine Profilseite mit Text und Kontakt bekommen, wie einen [Sponsor anlegen](#sponsor-aufnehmen) und nur `stufe` ändern.

## Sponsor ändern oder entfernen

Alles steht im Seitenkopf von `content/sponsor/KURZNAME.md`:

- **Stufe:** `stufe:` ändern. Die Logogröße passt sich an.
- **Logo tauschen:** neues Logo hinzufügen (wie oben), Pfad bei `logo:` eintragen, altes Bild löschen.
- **Stand:** Nummer bei `stand: ""` eintragen, sobald der Hallenplan steht. Die Nummer muss zum [Standplan](#standplan-einbinden) passen.
- **Stellenangebote:** unter `jobs:` je Stelle `titel` und `url`; für weitere Stellen die zwei Zeilen kopieren.
- **Noch nicht zeigen:** `draft: true` in den Seitenkopf; zum Zeigen die Zeile löschen.
- **Entfernen:** Datei und Logo löschen. `make pruefen` meldet Links, die noch auf die Profilseite zeigen.

```yaml
stufe: Silber
stand: "12"
jobs:
- titel: "GIS-Entwickler:in (m/w/d)"
  url: https://www.beispiel.de/jobs/gis/
- titel: "Werkstudent:in GIS (m/w/d)"
  url: https://www.beispiel.de/jobs/werkstudent/
```

## Standplan einbinden

Den Plan der Firmenausstellung erstellt die Orga als Bild (PNG oder SVG).

1. Bild hinzufügen. PNG mit dem Skript, SVG einfach nach `static/img/` kopieren:

   ```bash
   python3 werkzeug/bild.py ~/Downloads/Standplan.png --nach static/img
   ```

2. In `content/sponsor/_index.md` unter „Ausstellung“ Dateinamen und Beschreibung ersetzen und den Satz „Beispielplan …“ anpassen. Der Link um das Bild öffnet es groß, zum Vergrößern auf dem Handy:

   ```markdown
   [![Standplan der Firmenausstellung im Pausenfoyer mit 14 nummerierten Ständen](/img/standplan.png)](/img/standplan.png)
   ```

3. Das Beispielbild löschen; `make pruefen` meldet, wenn noch ein Link darauf zeigt.

Die Nummern im Plan müssen zu `stand:` in den Sponsorendateien passen; die Tabelle darunter zeigt, wer an welchem Stand steht.

## Call for Participation und pretalx abgleichen

Die Website führt: Den Text des Call for Participation nur auf der Website ändern (`content/callforpapers.md`, Formate in `data/formate.yaml`, Ticketregel in `content/bausteine/`). pretalx bekommt eine Kopie.

1. Text auf der Website ändern, `make pruefen`.
2. `make pretalx-text` schreibt den Text als `pretalx-cfp.md` (im Jahrgangsordner, wird nicht committet).
3. In pretalx unter Einstellungen → Call for Participation → Text den alten Text ganz ersetzen durch den Inhalt von `pretalx-cfp.md`, speichern.
4. Ein neues Format oder eine andere Dauer: zuerst in `data/formate.yaml` eintragen, dann in pretalx unter Call for Participation → Einreichungsarten genauso anlegen (Name wie im Feld `pretalx:`, Standarddauer wie `minuten:`).

`make pretalx-abgleich` (braucht Internet) vergleicht danach Text und Einreichungsarten in pretalx mit der Website und gibt einen Hinweis, solange etwas abweicht. `make pruefen` geht nie ins Netz und prüft pretalx nicht. Einreichungsarten mit Zugangscode (z. B. „Sonstiges“) zählen nicht mit.

## Vorträge von Sponsoren zuordnen

1. `make fahrplan` (braucht Internet) lädt den Fahrplan aus pretalx und schlägt Vorträge vor, deren Vortragende laut Biografie beim Sponsor arbeiten. Die Vorschläge stehen in der Sponsorendatei, immer mit `aktiv: false` und Beleg als Kommentar.
2. Jeden Vorschlag prüfen: Passt er, `aktiv: true` setzen, sonst stehen lassen (er wird nicht noch einmal vorgeschlagen). Achtung, der Beleg kann einen früheren Arbeitgeber nennen.
3. Fehlt ein Vortrag, selbst eintragen. Der Code steht im pretalx-Link hinter `/talk/`. Aus `vortraege: []` wird:

   ```yaml
   vortraege:
   - code: ABCDEF
     aktiv: true
   ```

4. Nach Fahrplanänderungen erneut `make fahrplan`. `make fahrplan-ansehen` zeigt die Vorschläge nur an.

## Open-Source-Engagement eines Sponsors zeigen

Die Profilseite kann im Abschnitt „Open Source“ zeigen, welche Open-Source-Projekte ein Sponsor betreut oder mit entwickelt. Die Angaben stammen aus der [Dienstleisterliste des FOSSGIS e.V.](https://dienstleister.fossgis.de/liste), wo die Firmen sie selbst eintragen.

1. `make dienstleister` (braucht Internet) lädt die Liste und schlägt für jeden Sponsor, dessen `website:` zur selben Domain gehört, den passenden Eintrag vor. Der Vorschlag steht danach in der Sponsorendatei, immer mit `aktiv: false`; das Terminal zeigt die Projekte.
2. Jeden Vorschlag prüfen: Passt er, `aktiv: true` setzen, sonst stehen lassen (er wird nicht noch einmal vorgeschlagen).

   ```yaml
   dienstleister:  # Eintrag im Dienstleisterverzeichnis des FOSSGIS e.V.; …
     name: beispiel
     aktiv: true
   ```

3. Wurde ein Sponsor nicht gefunden (andere Domain), aber steht in der Liste: unter `name:` den Namen aus der Adresse `…/firma/NAME` von Hand eintragen, dann erneut `make dienstleister`.
4. Vor der Veröffentlichung erneut `make dienstleister`, damit die Projekte aktuell sind. `make dienstleister-ansehen` zeigt die Vorschläge nur an.

Gezeigt werden nur Projekte, die die Firma betreut (Maintainer) oder mit entwickelt (Contributor); was sie nur einsetzt, nicht.

## Eckdaten und Werte im Text

Datum, Ort, Preise, Ticketstart und Links stehen nur in `data/konferenz.yaml`. Im Text steht ein Baustein, zum Beispiel `{{% wert "datum" %}}` (ergibt „9.–13. März 2027“) oder `[Ticketshop]({{% wert "links.shop" %}})`. Wochentage, Stornodatum und Ähnliches rechnet die Website aus. Alle Namen: [Werte im Text](REFERENZ.md#werte-im-text).

In `data/konferenz.yaml`:

```yaml
konferenz_beginn: "2027-03-09"
konferenz_ende: "2027-03-13"
```

Im Text:

```markdown
Die Konferenz findet vom {{% wert "datum" %}} statt.
Tickets gibt es im [Ticketshop]({{% wert "links.shop" %}}).
```

## Seite oder Bereich verbergen oder freischalten

Die Website wird schrittweise veröffentlicht, immer von Hand:

- **Seite** noch nicht zeigen: `draft: true` in den Seitenkopf; zum Freischalten die Zeile löschen.
- **Bereich mit Unterseiten** (z. B. Rahmenprogramm) noch nicht zeigen: im `_index.md` des Bereichs

  ```yaml
  cascade:
    draft: true
  ```

  Menüpunkt und Unterseiten verschwinden; zum Freischalten beide Zeilen löschen.
- **Einen Absatz vorbereiten**, aber noch nicht zeigen: zwischen `{{< entwurf >}}` und `{{< /entwurf >}}` setzen. `make pruefen` listet offene Entwürfe auf.

  ```markdown
  {{< entwurf >}}
  Die Exkursionen stehen ab Februar fest.
  {{< /entwurf >}}
  ```

**Verborgenes ansehen**, ohne etwas freizuschalten: statt `make vorschau` die Vorschau mit Entwürfen starten:

```bash
make vorschau-entwuerfe
```

Sie zeigt alles, was sonst verborgen ist: Seiten und Bereiche mit `draft: true` (oben mit der Leiste „Entwurf – diese Seite ist verborgen“), verborgene Partner und die Jobbörse, und Text aus `{{< entwurf >}}` (Überschriften mit „Entwurf:“, sonst gestrichelt umrahmt). Die echte Website und `make pruefen` bleiben davon unberührt.

Danach dem Orgateam Bescheid geben, damit veröffentlicht wird.

## Aufklappbare Einträge

Auf anderen Seiten als der FAQ (z. B. Aufgaben auf der Helfen-Seite):

```markdown
{{< frage "Beispielaufgabe (freiwillig)" "beispiel" >}}
Beschreibung, auch mit Listen und mehreren Absätzen.
{{< /frage >}}
```

Die zweite Angabe ist die kurze Adresse zum Verlinken (`/helfen/#beispiel`); ohne sie entsteht die Adresse aus dem Titel.

## Rahmenprogramm und Exkursionen

Alles steht in `data/rahmenprogramm.yaml`; daraus entstehen die Übersicht nach Tagen und die Exkursionsseite:

```yaml
- titel: "Mapathon"
  anker: mapathon                  # für Links: /rahmenprogramm/#mapathon
  termine: ["2027-03-11 17:00"]
  text: |
    Beschreibung in Markdown.
```

**Absagen:** `abgesagt: true` ergänzen (bleibt mit „Abgesagt“ sichtbar). **Entfernen:** den ganzen Block ab `- titel:` löschen. Exkursionen bekommen zusätzlich `exkursion:`; die Felder erklärt der Kopf der Datei.

## Team

Foto hinzufügen und einen Eintrag in `data/team.yaml` ergänzen (die Reihenfolge in der Datei ist die auf der Seite):

```bash
python3 werkzeug/bild.py ~/Downloads/Foto.jpg --nach static/team/img
```

```yaml
- name: "Vorname Nachname"
  rolle: "Programmkomitee"
  foto: "team/img/vorname-nachname.jpg"
```

## Hinweis in der Seitenleiste

Ein Eintrag in `data/hinweise.yaml` je Hinweis. Mit `ab`/`bis` den Zeitraum, mit `nur`/`ausser` die Seiten wählen. Abschalten: Eintrag löschen. Alle Felder erklärt der Kopf der Datei.

```yaml
- titel: "Workshop-Plätze frei"
  text: "Anmeldung bis Ende Februar"
  link: "/anmeldung/#Extras"
  ab: "2027-01-15"
  bis: "2027-02-28"
  ausser: ["/sponsor/*"]
```

## Jobbörse zeigen

Der Abschnitt „Jobbörse“ auf der Startseite steht in `content/jobboerse.md`. Zum Zeigen den Zeitraum im Text eintragen und die Zeile `draft: true` löschen; zum Ausblenden wieder einfügen. `make pruefen` meldet, wenn noch „TT.MM.“ im Text steht.

```yaml
---
title: "Jobbörse"
draft: true  # diese Zeile löschen, um den Abschnitt zu zeigen
---
```

## Ticketverkauf und Anmeldeseite

- **Ticketstart:** `shop_start` in `data/konferenz.yaml`. Anfangs darf nur der Monat dort stehen („Ticketverkauf ab Januar 2027“); den Ticketshop schaltet die Website erst ein, wenn der Tag eingetragen ist.
- **Vor Ort ausgebucht:** `vor_ort_ausgebucht: true` setzen und veröffentlichen lassen.
- **Preise, Leistungen, Extras:** `tickets`, `leistungen`, `extras` in `data/konferenz.yaml`. Preise immer in Anführungszeichen: `"385 €"`.
- **Text der Anmeldeseite:** `content/anmeldung/_index.md`. Was nur in einer Phase erscheinen soll, steht zwischen `{{% phase "shop" %}}` und `{{% /phase %}}` ([Phasen](REFERENZ.md#phasen)).

In `data/konferenz.yaml`:

```yaml
shop_start: "2027-01-07"     # vorher nur "2027-01"
vor_ort_ausgebucht: true
```

Im Text der Anmeldeseite:

```markdown
{{% phase "vor" %}}
Der Ticketverkauf beginnt {{% frist "shop_start" "am" %}}.
{{% /phase %}}
```

## Neue Seite

`content/SEITE.md` anlegen:

```markdown
---
title: "Barrierefreiheit"
description: "Wie barrierefrei die Konferenzorte sind und welche Hilfe es gibt."
nav: standort
---

Text der Seite.
```

`description` ist ein Satz für Suchmaschinen (40–160 Zeichen). `nav` sagt, welcher Menüpunkt hervorgehoben wird. Soll die Seite selbst ins Menü, in `data/konferenz.yaml` unter `menue:` an der gewünschten Stelle ergänzen:

```yaml
  - seite: barrierefreiheit
    text: Barrierefreiheit
```

Mit `nur_cfp: true` steht ein Menüpunkt nur während des Call for Participation im Menü (von `cfp_start` bis `cfp_ende` unter `fristen:`), so wie „Call for Participation“.

**Seite entfernen:** Datei löschen; `make pruefen` meldet Links, die ins Leere führen.

## Bild hinzufügen

```bash
python3 werkzeug/bild.py ~/Downloads/Foto.JPG --nach static/programm/img
```

Das Skript verkleinert, entfernt Metadaten (z. B. GPS-Ort) und benennt die Datei nach den Regeln. `make bilder` bringt alle Bilder in `static/` auf diesen Stand. Grenzen je Ordner: [Bilder](REFERENZ.md#bilder).

## Nach der Konferenz

In `data/konferenz.yaml` unter `links:` die Adressen für `videos` (und gegebenenfalls `videos_tib`, `videos_youtube`, `tagungsband`) eintragen. Sie erscheinen nach Konferenzende automatisch auf der Programmseite; `tagungsband` leer heißt ohne Tagungsband.

Bis die Aufzeichnungen wirklich da sind, steht `videos_online: false`; die Website sagt dann „Die Aufzeichnungen erscheinen nach und nach“ und zeigt noch keinen Knopf „Vorträge ansehen“. Sind die Videos online, auf `true` setzen und veröffentlichen.

Für die Startseite außerdem, wenn vorhanden: `links.feedback` (Umfrage, zeigt die Karte „Feedback geben“; wieder leeren, wenn die Umfrage endet) und `naechste_konferenz` (Termin und Ort des nächsten Jahres, zeigt die Karte „Nächste Konferenz“).

```yaml
videos_online: true
naechste_konferenz:
  text: "Die FOSSGIS-Konferenz JJJJ findet vom … in … statt."
  link: "https://www.beispiel.de/"
links:
  videos: "https://media.ccc.de/c/fossgis2027"
  feedback: "https://www.beispiel.de/umfrage"
  tagungsband: "https://www.beispiel.de/tagungsband-2027.pdf"
```
