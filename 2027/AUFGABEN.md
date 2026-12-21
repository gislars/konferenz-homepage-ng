# Aufgaben: so geht's

Schritt-für-Schritt-Anleitungen für die Pflege der Konferenz-Website, jeweils mit Beispiel. Den Überblick („Was ändere ich wo?“), den Ablauf mit Pull Request und das Glossar enthält die [LIESMICH](LIESMICH.md); alle Bausteine und Felder im Detail die [Referenz](REFERENZ.md). In Befehlen und Dateinamen sind Wörter in Großbuchstaben Platzhalter, die man durch den passenden Wert ersetzt, z. B. `content/sponsor/KURZNAME.md` → `content/sponsor/beispiel.md`. Pfade wie `~/Downloads/…` verstehen die Werkzeuge auch in Anführungszeichen; Anführungszeichen braucht es, sobald ein Name oder Pfad Leerzeichen enthält.

**Inhalt:** [Text ändern](#text-ändern-verlinken-bild-einfügen) · [Datei zum Herunterladen](#datei-zum-herunterladen-pdf) · [Bildungszeit](#bildungszeit) · [FAQ](#faq-frage-ergänzen) · [Frist](#frist-eintragen-oder-ändern) · [Sponsor aufnehmen](#sponsor-aufnehmen) · [Medienpartner, Veranstalter, Kooperation](#medienpartner-veranstalter-oder-kooperationspartner-aufnehmen) · [Sponsor ändern oder entfernen](#sponsor-ändern-oder-entfernen) · [Standplan](#standplan-einbinden) · [Call for Participation und pretalx](#call-for-participation-und-pretalx-abgleichen) · [Vorträge von Sponsoren](#vorträge-von-sponsoren-zuordnen) · [Open-Source-Engagement](#open-source-engagement-eines-sponsors-zeigen) · [Eckdaten und Werte](#eckdaten-und-werte-im-text) · [Verbergen oder freischalten](#seite-oder-bereich-verbergen-oder-freischalten) · [Aufklappbare Einträge](#aufklappbare-einträge) · [Standort und Hotels](#standort-anreise-hotels-und-karte) · [Rahmenprogramm und Exkursionen](#rahmenprogramm-und-exkursionen) · [Team](#team) · [Hinweis in der Seitenleiste](#hinweis-in-der-seitenleiste) · [Jobbörse](#jobbörse-zeigen) · [Ticketverkauf und Anmeldeseite](#ticketverkauf-und-anmeldeseite) · [Neue Seite](#neue-seite) · [Bild hinzufügen](#bild-hinzufügen) · [Nach der Konferenz](#nach-der-konferenz)

## Text ändern, verlinken, Bild einfügen

Texte sind Markdown: `**fett**`, `*kursiv*`, Listen mit `-`. Keine eigenen Farben oder Schriftgrößen.

**Welche Datei?** Die Adresse sagt es: `/standort/` ist `content/standort.md`, `/rahmenprogramm/` (ein Bereich mit Unterseiten) ist `content/rahmenprogramm/_index.md`, `/rahmenprogramm/exkursionen/` ist `content/rahmenprogramm/exkursionen.md`. Termine, Team, Preise und Hinweise stehen dagegen in `data/` (siehe Tabelle in der [LIESMICH](LIESMICH.md#was-ändere-ich-wo)). Im Zweifel, oder bei einer Meldung „Tippfehler auf der Seite …“, ein paar Wörter aus dem Satz suchen; das zeigt Datei, Zeile und Seite:

```bash
make finden TEXT="Garderobe ist geöffnet"
```

- **Link auf eine andere Seite:** `[Anmeldung](/anmeldung/)`, ohne Jahreszahl; die Website ergänzt sie. Auf einen Abschnitt: `[Extras](/anmeldung/#Extras)`. Die Sponsorenseite heißt `/sponsoren/`.
- **Link nach außen:** `[Ticketshop](https://…)`. Links öffnen keinen neuen Tab.
- **Bild:** erst [hinzufügen](#bild-hinzufügen), dann `![Was auf dem Bild zu sehen ist](/programm/img/beispiel.png)`. Der Text in den eckigen Klammern ist Pflicht; er wird vorgelesen.
- **Überschriften:** `###` beginnt einen Abschnitt und erscheint unter „Auf dieser Seite“, `####` ist eine Zwischenüberschrift. Den Seitentitel nicht wiederholen.
- **Anrede:** Sie. Nur die Seite Helfen duzt (dort erklärt).

```markdown
### Anreise

Mit der Bahn bis Heidelberg Hbf, weiter mit der **Straßenbahn**.
Alles zu Preisen steht auf der [Anmeldeseite](/anmeldung/#Extras),
das Programm im [Fahrplan](https://pretalx.com/…).

![Lageplan mit den Hörsälen und dem Foyer](/programm/img/beispiel.png)
```

## Datei zum Herunterladen (PDF)

Dokumente zum Herunterladen liegen in `static/data/`. Bescheide zur Bildungszeit legt `make bildungszeit` selbst ab, siehe [Bildungszeit](#bildungszeit). Nicht verwechseln mit dem Ordner `data/`, der die Eckdaten enthält.

1. Datei nach `static/data/` kopieren und dabei sauber benennen: nur Kleinbuchstaben, Ziffern und Bindestriche, vorn das Datum des Dokuments, falls bekannt:

   ```bash
   cp ~/Downloads/"Bescheid Land 2027.pdf" static/data/JJJJ-MM-TT-bescheid-land.pdf
   ```

2. Verlinken ohne `static`: `[Download Anerkennungsbescheid](/data/JJJJ-MM-TT-bescheid-land.pdf)`.
3. `make pruefen` meldet Links auf Dateien, die es nicht gibt.

## Bildungszeit

Der Stand je Bundesland steht in `data/bildungszeit.yaml`; die Seite `/anmeldung/bildungszeit/` baut ihre vier Listen (anerkannt, beantragt, abgelehnt, kein Antrag) daraus, alphabetisch. Jedes Land steht dort genau einmal, es kann also nicht in zwei Listen zugleich stehen.

Anerkennung mit Bescheid (kopiert das PDF nach `static/data/`, setzt das Land auf „anerkannt“ und verlinkt den Bescheid):

```bash
make bildungszeit LAND=Thüringen BESCHEID="~/Downloads/Bescheid Thüringen.pdf"
```

Nur den Stand ändern, z. B. Antrag gestellt oder abgelehnt:

```bash
make bildungszeit LAND=Hessen STATUS=beantragt
make bildungszeit LAND=Hessen STATUS=abgelehnt
```

Erlaubt sind `anerkannt`, `beantragt`, `abgelehnt`, `kein_antrag` und `leer` (Stand offen, das Land erscheint in keiner Liste); Umlaute im Land dürfen auch als `ue` geschrieben werden. Ohne Werkzeug geht es auch von Hand in `data/bildungszeit.yaml` (Felder im Kopf der Datei erklärt). Die Texte zwischen den Listen stehen in `content/anmeldung/bildungszeit.md`.

## FAQ-Frage ergänzen

In `content/faq.md` ist `##` ein Themenbereich und `###` eine Frage; alles darunter ist die Antwort:

```markdown
## Ticket

### Gibt es Tagestickets?

Nein.
```

Suche, Aufklappen und eine eigene Adresse je Frage (`/faq/#gibt-es-tagestickets`) entstehen automatisch. Antworten kurz halten und auf die Fachseite verlinken.

- **Vorher nachsehen,** ob es die Frage schon gibt: `grep -n "^###" content/faq.md` listet alle Fragen. Gibt es eine ähnliche, lieber deren Antwort ergänzen.
- Die FAQ spricht mit **Sie** an.
- **E-Mail-Adressen** nicht ausschreiben, sondern den Baustein nehmen: `{{< mail an="orga" >}}` (alle Adressen: [Werte im Text](REFERENZ.md#werte-im-text)).

## Frist eintragen oder ändern

Termine wie Call for Papers, Tagungsband oder Drucksachen stehen in `data/konferenz.yaml` unter `fristen:`, im Text steht nur der Name:

```yaml
fristen:
  cfp_ende: "2026-11-01"                    # Tag steht fest
  programm_veroeffentlichung: "2027-01"     # nur der Monat steht fest
```

Im Text: `bis {{% frist "cfp_ende" %}}` ergibt „bis 1. November 2026“, bei nur einem Monat „bis November 2026“. Für „am“/„im“: `{{% frist "programm_veroeffentlichung" "am" %}}`.

- **Ändern:** nur das Datum in `konferenz.yaml`; alle Stellen im Text ändern sich mit. Fristen, die davon abhängen, mitprüfen (z. B. beginnt das Voting nach dem Ende des Call for Participation); `make pruefen` warnt, wenn die Reihenfolge nicht mehr stimmt.
- **Call for Participation verlängert:** zusätzlich in pretalx den Einreichungsschluss ändern, `make pretalx-text` (siehe [pretalx abgleichen](#call-for-participation-und-pretalx-abgleichen)) und in `content/callforpapers.md` den Zusatz „(keine Verlängerung)“ streichen (steht zweimal).
- **Später den Tag eintragen:** `"2027-01"` durch `"2027-01-12"` ersetzen.
- **Neue Frist:** Zeile unter dem passenden Thema ergänzen, Name kurz, klein, mit `_`, ähnlich wie die Namen daneben.
- **Datum im Text:** Ein Datum der Konferenz (z. B. Buchungsschluss im Hotelkontingent) nie fest in den Text schreiben, sondern als Frist anlegen und mit `{{% frist "name" %}}` einsetzen. `make pruefen` meldet feste Daten im Text.

Alle Schreibweisen: [Fristen im Text](REFERENZ.md#fristen-im-text).

## Sponsor aufnehmen

1. Datei anlegen, mit Logo: `make sponsor NAME="Beispiel GmbH" LOGO=~/Downloads/Logo.png`. Enthält ein Name oder Pfad Leerzeichen, gehört er in Anführungszeichen. Das erzeugt `content/sponsor/beispiel-gmbh.md` mit allen Feldern; die Profilseite heißt dann `/sponsor/beispiel-gmbh/`. Das Logo wird verkleinert, ohne Metadaten als `static/img/s/beispiel-gmbh.png` abgelegt und wie der Name schon eingetragen. Ohne `LOGO=…` bleibt das Feld `logo` leer.
2. Im Seitenkopf (der Block zwischen den beiden `---` am Anfang) mindestens `stufe` und `website` ausfüllen, darunter den Beschreibungstext. Die Kommentare in der Datei sagen, was wohin gehört. `weight` ist freiwillig: Ohne Zahl stehen die Sponsoren einer Stufe nach Namen; soll einer weiter vorn stehen, Zahlen vergeben (siehe [Reihenfolge](REFERENZ.md#sponsoren)).
3. `make pruefen`.
4. Kommt der Sponsor mit Stand, Vorträgen oder Eintrag in der Dienstleisterliste, weiter bei [Stand](#sponsor-ändern-oder-entfernen), [Vorträge](#vorträge-von-sponsoren-zuordnen) und [Open Source](#open-source-engagement-eines-sponsors-zeigen).

Pakete und Preise des Sponsorings stehen nicht auf der Website, nur in der Sponsoringbroschüre (`links.sponsoring_pdf` in `data/konferenz.yaml`); so gibt es eine verbindliche Fassung. Wer Preise auf der Website möchte, klärt das im Orgateam.

```bash
make sponsor NAME="Beispiel GmbH" LOGO=~/Downloads/Logo.png
```

Im Seitenkopf von `content/sponsor/beispiel-gmbh.md` dann zum Beispiel:

```yaml
title: "Beispiel GmbH"  # schon eingetragen
stufe: Gold  # Platin, Gold, Silber, Bronze, …
logo: img/s/beispiel-gmbh.png  # schon eingetragen
website: https://www.beispiel.de/
```

**Vorhandene Zeilen ausfüllen, keine neuen schreiben.** Steht ein Feld doppelt, bricht der Bau ab. Leere Felder (`""`) einfach stehen lassen; sie erscheinen nicht.

- **Kurzsatz:** `kurz` ist freiwillig; ohne ihn bleibt die Zeile unter dem Namen leer.
- **Text kommt später:** den Satz „Beschreibung des Unternehmens in Markdown.“ löschen; die Seite zeigt dann Logo, Kurzsatz und Kontakt. `make pruefen` warnt, solange der Satz noch dasteht.
- **Langer Name:** Dateiname und Adresse entstehen aus `NAME`. Für einen kürzeren Dateinamen `KURZ=` angeben, der volle Name bleibt im Feld `title`: `make sponsor NAME="Beispiel Geodaten und Karten GmbH" KURZ="beispiel"`. Die Rechtsform (GmbH, GbR, AG) darf im Dateinamen fehlen.

## Medienpartner, Veranstalter oder Kooperationspartner aufnehmen

Diese erscheinen meist nur als Logo, das direkt auf ihre Website verlinkt, ohne eigene Profilseite. Dafür reicht eine kurze Datei:

1. Datei `content/sponsor/KURZNAME.md` (z. B. `beispiel.md`) mit diesem Inhalt anlegen und die Werte ersetzen:

   ```yaml
   ---
   title: Beispiel-Medienpartner
   stufe: Medienpartner          # oder Veranstalter, Kooperation
   logo: ""                      # trägt Schritt 2 ein
   website: https://www.beispiel.de/
   build:
     render: never               # keine eigene Profilseite, das Logo verlinkt auf website
   ---
   ```

2. Logo dazu: `make logo KURZ=beispiel LOGO="~/Downloads/Logo.png"`. Breite Banner wirken als Logo sehr klein; besser um ein kompaktes Logo bitten.
3. `make pruefen`.

Soll ein Partner doch eine Profilseite mit Text und Kontakt bekommen, wie einen [Sponsor anlegen](#sponsor-aufnehmen) und nur `stufe` ändern.

## Sponsor ändern oder entfernen

Alles steht im Seitenkopf von `content/sponsor/KURZNAME.md`:

- **Stufe:** `stufe:` ändern. Die Logogröße passt sich an.
- **Reihenfolge:** `weight:` innerhalb der Stufe, kleinere Zahl weiter vorn (z. B. 10, 20, 30); `0` = nach Namen, hinter denen mit Zahl. Wechselt ein Sponsor die Stufe, die Zahl und die Länge des Texts prüfen (Höchstlänge siehe Text).
- **Logo tauschen:** `make logo KURZ=KURZNAME LOGO="~/Downloads/Logo neu.png"` (KURZNAME wie die Sponsorendatei ohne `.md`). Das bereitet das Logo auf, trägt es bei `logo:` ein und löscht das alte Bild, wenn es sonst niemand nutzt.
- **Text:** steht unter dem zweiten `---`. Website, Programmheft und Tagungsband sollten denselben Text haben. Höchstlänge mit Leerzeichen: Platin 2000, Gold 1050, Silber 700, Bronze 300 Zeichen; `make pruefen` nennt die Zeichenzahl, solange der Text zu lang ist.
- **Social Media und weitere Links:** unter `social:` bzw. `links:` je Eintrag zwei Zeilen (`name`/`url` bzw. `text`/`url`). Einen Eintrag entfernen: beide Zeilen löschen; war es der letzte, `- name: ""` und `url: ""` stehen lassen.
- **Stand:** Nummer bei `stand: ""` eintragen, sobald der Hallenplan steht. Die Nummer muss zum [Standplan](#standplan-einbinden) passen; vergebene Nummern zeigt `grep '^stand:' content/sponsor/*.md`.
- **Stellenangebote:** unter `jobs:` je Stelle `titel` und `url`; für weitere Stellen die zwei Zeilen kopieren.
- **Noch nicht zeigen:** `draft: true` in den Seitenkopf; zum Zeigen die Zeile löschen.
- **Für alle Sponsoren auf einmal ausblenden** (z. B. Standnummern, bis der Standplan fertig ist, oder Vorträge, bis das Programm veröffentlicht ist): in `data/konferenz.yaml` unter `sponsoren_zeigen:` den Schalter auf `false` setzen (`platin_leiste`, `stellen`, `dienstleister`, `vortraege`, `stand`). Die Einträge in den Sponsordateien bleiben stehen; mit `true` erscheinen sie wieder. Die Jobbörse betrifft das nicht.
- **Entfernen** (Sponsor hat abgesagt): Datei und Logo löschen (der Pfad steht bei `logo:`, davor `static/`, z. B. `static/img/s/KURZNAME.png`); Git hebt die alte Fassung auf. Nur vorläufig ausblenden: `draft: true`. Hatte er einen Stand, ist die Nummer frei; [Standplan](#standplan-einbinden) prüfen. `make pruefen` meldet Links, die noch auf die Profilseite zeigen.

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

1. Bild hinzufügen. PNG mit `make bild`, SVG einfach als `static/img/standplan.svg` kopieren. Mit `NAME` heißt die Datei immer `standplan.png`, egal wie der Anhang heißt:

   ```bash
   make bild BILD=~/Downloads/Standplan_v2_final.png ORDNER=img NAME="Standplan"
   ```

2. In `content/sponsor/_index.md` unter „Ausstellung“ Dateinamen und Beschreibung ersetzen (auch die Zahl der Stände) und den Satz „Beispielplan …“ anpassen. Der Link um das Bild öffnet es groß, zum Vergrößern auf dem Handy:

   ```markdown
   [![Standplan der Firmenausstellung im Pausenfoyer mit 14 nummerierten Ständen](/img/standplan.png)](/img/standplan.png)
   ```

3. Das Beispielbild löschen; `make pruefen` meldet, wenn noch ein Link darauf zeigt.

Die Nummern im Plan müssen zu `stand:` in den Sponsorendateien passen (`grep '^stand:' content/sponsor/*.md`); die Tabelle darunter zeigt, wer an welchem Stand steht. **Neue Fassung des Plans:** denselben Befehl noch einmal; die Datei wird ersetzt, die Bildzeile bleibt. Nur die Beschreibung prüfen.

## Call for Participation und pretalx abgleichen

Die Website führt: Den Text des Call for Participation nur auf der Website ändern (`content/callforpapers.md`, Formate in `data/formate.yaml`, Ticketregel in `content/bausteine/`). pretalx bekommt eine Kopie.

1. Text auf der Website ändern, `make pruefen`.
2. `make pretalx-text` schreibt den Text als `pretalx-cfp.md` (im Jahrgangsordner, wird nicht committet).
3. In pretalx unter Einstellungen → Call for Participation → Text den alten Text ganz ersetzen durch den Inhalt von `pretalx-cfp.md`, speichern.
4. Ein neues Format oder eine andere Dauer: zuerst in `data/formate.yaml` eintragen, dann in pretalx unter Call for Participation → Einreichungsarten genauso anlegen (Name wie im Feld `pretalx:`, Standarddauer wie `minuten:`).

`make pretalx-abgleich` (braucht Internet) vergleicht danach Text und Einreichungsarten in pretalx mit der Website und gibt einen Hinweis, solange etwas abweicht. `make pruefen` geht nie ins Netz und prüft pretalx nicht. Einreichungsarten mit Zugangscode (z. B. „Sonstiges“) zählen nicht mit.

## Vorträge von Sponsoren zuordnen

1. `make fahrplan` (braucht Internet) lädt den Fahrplan aus pretalx und schlägt Vorträge vor, deren Vortragende laut Biografie beim Sponsor arbeiten. Die Vorschläge stehen in der Sponsorendatei, immer mit `aktiv: false`, dazu Titel, Art, Beginn und Raum. `aktiv: false`, weil die Zuordnung auf der Suche nach dem Firmennamen in der Biografie beruht und nicht immer stimmt: Eine Biografie kann auch einen früheren Arbeitgeber oder einen Kunden nennen. Auf die Website kommt ein Vortrag erst, wenn ihr ihn geprüft habt. Wer die Firma nennt und an welcher Stelle der Biografie, zeigt die Ausgabe im Terminal; `make fahrplan-ansehen` zeigt das für alle noch offenen Vorschläge, auch später. In die Sponsordatei kommt es nicht, weil es personenbezogene Angaben sind.
2. Jeden Vorschlag prüfen: Passt er, `aktiv: true` setzen und den Kommentar `# Vorschlag…` löschen. Passt er nicht, `aktiv: false` lassen und nur den Kommentar löschen; der Vortrag wird nicht noch einmal vorgeschlagen und gilt nicht mehr als offen. Der Kommentar hilft beim Prüfen:
   - `# Vorschlag, Arbeitgeber laut Biografie`: Die Biografie nennt die Firma ohne Hinweis auf früher; meist passt es.
   - `# Vorschlag, prüfen: frühere Stelle?`: Im selben Satz steht z. B. „zuvor“ oder „bis 2020“; in pretalx nachlesen.
   - `# Vorschlag, prüfen: Firma nicht in der Biografie`: Die Firma steht dort (nicht mehr) oder nur in einem Link; in pretalx nachlesen.
3. Fehlt ein Vortrag, selbst eintragen. Der Code steht im pretalx-Link hinter `/talk/`. Aus `vortraege: []` wird der Eintrag unten, zunächst nur mit `code` und `aktiv`; `make fahrplan` ergänzt den Rest. Erst dann erscheint er (`make pruefen` warnt bis dahin).
4. Nach Fahrplanänderungen `make fahrplan DOWNLOAD=1`; es hält alle Einträge mit `# make fahrplan` aktuell. Ohne `DOWNLOAD=1` nimmt es den zuletzt heruntergeladenen Fahrplan aus `zwischenspeicher/` (nicht in Git) und sagt, wann er geladen wurde. `make fahrplan-ansehen` zeigt nur an.

   ```yaml
   vortraege:
   - code: ABCDEF  # make fahrplan, 2027-02-10
     aktiv: true
     titel: "Titel des Vortrags"
     art: "Vortrag"
     beginn: "2027-03-10 16:30"
     raum: "audiMAX"
   ```

**Von Hand berichtigen** (z. B. Raum anders als in pretalx): das Kennzeichen `# make fahrplan, …` hinter dem Code löschen und die Zeile ändern. `make fahrplan` lässt den Eintrag dann, wie er ist, und nennt Abweichungen nur im Terminal. **Zurück zur Automatik:** `# make fahrplan` wieder hinter den Code schreiben (das Datum ergänzt `make fahrplan`) oder die Zeilen `titel` bis `raum` löschen.

## Open-Source-Engagement eines Sponsors zeigen

Die Profilseite kann im Abschnitt „Open Source“ zeigen, welche Open-Source-Projekte ein Sponsor betreut oder mit entwickelt. Die Angaben stammen aus der [Dienstleisterliste des FOSSGIS e.V.](https://dienstleister.fossgis.de/liste), wo die Firmen sie selbst eintragen.

1. `make dienstleister` (braucht Internet) lädt die Liste und schlägt für jeden Sponsor, dessen `website:` zur selben Domain gehört, den passenden Eintrag vor. Der Vorschlag steht danach in der Sponsorendatei, immer mit `aktiv: false`, dazu die Projekte. `aktiv: false`, weil eine gleiche Domain nicht sicher dieselbe Firma bedeutet (z. B. Tochterfirma) und noch offen ist, ob die Angaben aus dem Verzeichnis gezeigt werden dürfen (`OFFENE-FRAGEN.md`).
2. Jeden Vorschlag prüfen: Passt er, `aktiv: true` setzen, sonst stehen lassen (er wird nicht noch einmal vorgeschlagen).

   ```yaml
   dienstleister:  # …
     name: beispiel  # make dienstleister, 2027-02-10
     aktiv: true
     betreut:
     - {titel: "Projekt A", url: "https://projekt-a.beispiel.de/"}
     unterstuetzt: []
   ```

3. Wurde ein Sponsor nicht gefunden (andere Domain), aber steht in der Liste: unter `name:` den Namen aus der Adresse `…/firma/NAME` von Hand eintragen, dann erneut `make dienstleister`.
4. Vor der Veröffentlichung `make dienstleister DOWNLOAD=1`; es hält alle Blöcke mit `# make dienstleister` aktuell. Ohne `DOWNLOAD=1` nimmt es die zuletzt heruntergeladene Liste aus `zwischenspeicher/`. `make dienstleister-ansehen` zeigt nur an.

Von Hand berichtigen und zurück zur Automatik wie bei den Vorträgen, mit dem Kennzeichen hinter `name:`.

Gezeigt werden nur Projekte, die die Firma betreut (Maintainer) oder mit entwickelt (Contributor); was sie nur einsetzt, nicht.

## Eckdaten und Werte im Text

Datum, Ort, Preise, Ticketstart und Links stehen nur in `data/konferenz.yaml`. Im Text steht ein Baustein, zum Beispiel `{{% wert "datum" %}}` (ergibt „9.–13. März 2027“) oder `[Ticketshop]({{% wert "links.shop" %}})`. Wochentage, Stornodatum und Ähnliches rechnet die Website aus. Alle Namen: [Werte im Text](REFERENZ.md#werte-im-text).

In `data/konferenz.yaml`:

```yaml
konferenz_beginn: "JJJJ-03-09"
konferenz_ende: "JJJJ-03-13"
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

## Standort, Anreise, Hotels und Karte

Alles steht auf einer Seite, `content/standort.md` (Adresse `/standort/`), mit Abschnitten für Konferenzort, Vor Ort (Hilfe, Garderobe, WLAN, Barrierefreiheit), Anreise und Unterkünfte.

- **Hotel ergänzen oder entfernen:** in `content/standort.md` unter „Unterkünfte und Hotels“ eine Zeile der passenden Liste, z. B. `- [Hotel Beispiel](https://www.beispiel.de/)`.
- **Hotelkontingent:** der Link steht unter „Serviceangebot …“ in derselben Datei.
- **Anreise, WLAN, Garderobe:** Text im jeweiligen Abschnitt ändern. Die FAQ verweist für Garderobe und WLAN nur hierher; Ort und Zeiten stehen nur auf dieser Seite.
- **Adresse eines Gebäudes:** nicht im Text, sondern unter `ort.gebaeude` in `data/konferenz.yaml`; sie erscheint dann überall, wo `{{< adresse >}}` steht, und für Suchmaschinen.
- **Karte (Gebäude, Hotels, Haltestellen auf der Karte):** wird in uMap selbst bearbeitet, nicht hier; die Website zeigt die Karte nur an. Die Adresse der Karte steht im Baustein `{{< karte … adresse="…" >}}` oben in `content/standort.md` und ändert sich nur bei einer neuen Karte.

## Rahmenprogramm und Exkursionen

Alles steht in `data/rahmenprogramm.yaml`; daraus entstehen die Übersicht nach Tagen und die Exkursionsseite:

```yaml
- titel: "Mapathon"
  anker: mapathon                  # für Links: /rahmenprogramm/#mapathon
  termine: ["2027-03-11 17:00"]
  text: |
    Beschreibung in Markdown.
```

- **Verschieben:** Datum in `termine` (und `zeitangabe`) ändern, `anker` nicht ändern, weil andere Seiten darauf verlinken. Anmeldeseite und Wochenübersicht ziehen von selbst mit; Texte wie „am ersten Abend“ mit anpassen. Die Grafik „Programm im Überblick“ (`content/programm/_index.md`) zeigt einige Termine ebenfalls; sie muss dann neu erstellt werden.
- **Absagen:** `abgesagt: true` irgendwo im Block ergänzen, z. B. unter `termine:` (bleibt mit „Abgesagt“ sichtbar, im Kalender als abgesagt). **Entfernen:** den ganzen Block ab `- titel:` löschen. Steht der Termin in der Grafik „Programm im Überblick“, auch diese anpassen.
- **Neu:** einen Block kopieren und einen eigenen `anker` vergeben (klein, mit Bindestrichen).
- **Beim Ticketkauf dazubuchbar** (z. B. die Abendveranstaltung): in `data/konferenz.yaml` unter `extras:` einen Eintrag wie beim T-Shirt anlegen (`name`, `preis`, `hinweis`) und statt `wann` die Zeile `rahmenprogramm: ANKER` (Anker des Termins). Tag und Link kommen dann aus dem Rahmenprogramm, Preis und Hinweis erscheinen auch beim Termin.
- **Höhepunkt des Tages:** `hoehepunkt: true`; der Titel steht dann auf der Startseite unter „Die Konferenzwoche“ beim Tag des Termins und wandert beim Verschieben mit. Ist der Titel zu lang, statt `true` einen kurzen Text: `hoehepunkt: "Mitgliederversammlung"`. Gesetzt nur bei Abendveranstaltung und Mitgliederversammlung; weitere Termine machen die Übersicht auf der Startseite zu voll.
- **Ticketshop:** Exkursionen und Extras mit Anmeldung legt das Orgateam auch im Ticketshop an bzw. schließt sie dort bei einer Absage; die Website ändert den Ticketshop nicht.
- **Exkursion:** zusätzlich `exkursion:` mit `treffpunkt` und `anmeldung` (Pflicht), `betreuung` und `dauer` (freiwillig). Plätze und Kosten gehören in `anmeldung`:

  ```yaml
  - titel: "Stadtführung"
    anker: stadtfuehrung
    termine: ["2027-03-13 10:00"]
    text: |
      Beschreibung in Markdown.
    exkursion:
      treffpunkt: "Universitätsplatz"
      dauer: "2 Stunden"
      anmeldung: "im Ticketshop unter Extras, kostenlos, 15 Plätze"
  ```

## Team

Neue Person, Foto direkt vom Handy oder aus der Mail:

```bash
make team NAME="Vorname Nachname" ROLLE="Programmkomitee" FOTO="~/Downloads/IMG_2041.jpg"
```

Das verkleinert das Foto, entfernt Ort und Kameradaten, legt es als `static/team/img/vorname-nachname.jpg` ab und trägt die Person in `data/team.yaml` ein: am Ende der Personen, vor den Teams (Zeile `# Teams`). `LINK="https://…"` fügt eine Website hinzu; ohne `FOTO` erscheint das Konferenzlogo.

Ändern, Reihenfolge, entfernen: von Hand in `data/team.yaml` (die Reihenfolge in der Datei ist die auf der Seite). **Person entfernen:** den Eintrag löschen und ihr Foto in `static/team/img/` ebenfalls (Git hebt es auf). Übernimmt jemand die Rolle, den neuen Eintrag an dieselbe Stelle setzen. Foto später nachtragen oder tauschen, wie bei `make logo`:

```bash
make team NAME="Vorname Nachname" FOTO="~/Downloads/foto.jpg"
```

Steht die Person schon in `data/team.yaml`, tauscht das nur das Foto und trägt es im Feld `foto` ein; ein altes Foto wird gelöscht, wenn es sonst niemand nutzt. Den Namen genau so schreiben wie in der Datei.

## Hinweis in der Seitenleiste

Ein Eintrag in `data/hinweise.yaml` je Hinweis. Mit `ab`/`bis` oder `phase` den Zeitraum, mit `nur`/`ausser` die Seiten wählen. Alle Felder erklärt der Kopf der Datei.

Ein Hinweis erscheint und verschwindet von selbst, auf eine von zwei Arten:

- **Feste Tage** mit `ab` und `bis` (`"JJJJ-MM-TT"`), für einmalige Meldungen. Ansehen vorab: in `make vorschau` im Kasten „Test“ ein Datum wählen.
- **Phase** mit `phase`, für Hinweise, die jedes Jahr wiederkommen: `vor` (bis zum Ticketverkauf), `shop` (Ticketverkauf), `woche` (Konferenzwoche), `nach` (danach). Die Tage kommen aus `data/konferenz.yaml`, fürs nächste Jahr ist nichts zu ändern; auf der alten Website verschwindet der Hinweis nach der Konferenz. Ansehen vorab: im Kasten „Test“ die Phase wählen.

Ohne `bis` und ohne `phase` endet ein Hinweis mit der Konferenz (`konferenz_ende`), damit er nicht für immer auf der Website dieses Jahrgangs stehen bleibt. Soll er auch danach erscheinen: ein `bis`-Datum eintragen, oder `phase: nach` (dann bleibt er für immer).

```yaml
- titel: "Jetzt Ticket sichern"
  link: "/anmeldung/"
  phase: shop             # mehrere: phase: [shop, woche]
```

Ausblenden von Hand: Eintrag löschen, oder vor jede seiner Zeilen ein `#` setzen (auskommentieren). Ein auskommentierter Hinweis lässt sich später wieder einschalten, indem man die `#` entfernt:

```yaml
# - titel: "Workshop-Plätze frei"
#   text: "Anmeldung bis Ende Februar"
#   link: "/anmeldung/#Extras"
```

```yaml
- titel: "Workshop-Plätze frei"
  text: "Anmeldung bis Ende Februar"
  link: "/anmeldung/#Extras"
  ab: "2027-01-15"
  bis: "2027-02-28"
  ausser: ["/sponsor/*"]
```

## Jobbörse zeigen

Der Abschnitt „Jobbörse“ auf der Startseite steht in `content/jobboerse.md`. Zum Zeigen die Zeile `draft: true` löschen; zum Ausblenden wieder einfügen. Der Text nennt die Pinnwand vor Ort und die digitale Jobbörse: Für die digitale den Zeitraum statt „TT.MM.“ eintragen; gibt es sie nicht oder stehen die Daten noch nicht fest, den zweiten Absatz (ab „In Kooperation mit“) löschen. `make pruefen` meldet, wenn noch „TT.MM.“ im Text steht.

```yaml
---
title: "Jobbörse"
draft: true  # diese Zeile löschen, um den Abschnitt zu zeigen
---
```

## Ticketverkauf und Anmeldeseite

- **Ticketstart:** `shop_start` in `data/konferenz.yaml`. Anfangs darf nur der Monat dort stehen („Ticketverkauf ab Januar 2027“); den Ticketshop schaltet die Website erst ein, wenn der Tag eingetragen ist.
- **Vor Ort ausgebucht:** `vor_ort_ausgebucht: true` setzen und veröffentlichen lassen.
- **Preise, Leistungen, Extras:** `tickets`, `leistungen`, `extras` in `data/konferenz.yaml`. Preise immer in Anführungszeichen: `"999 €"`. Ein Preis steht nur dort; Anmeldeseite, Startseite und der Bereich „0–… €“ für Beitragende passen sich an.
- **Text der Anmeldeseite:** `content/anmeldung/_index.md`. Was nur in einer Phase erscheinen soll, steht zwischen `{{% phase "shop" %}}` und `{{% /phase %}}` ([Phasen](REFERENZ.md#phasen)).

In `data/konferenz.yaml`:

```yaml
shop_start: "JJJJ-01-15"     # vorher nur "JJJJ-01"
vor_ort_ausgebucht: true
```

Im Text der Anmeldeseite:

```markdown
{{% phase "vor" %}}
Der Ticketverkauf beginnt {{% frist "shop_start" "am" %}}.
{{% /phase %}}
```

## Neue Seite

`content/SEITE.md` anlegen. Eine Unterseite eines Bereichs (z. B. unter Anmeldung) kommt in dessen Ordner, `content/anmeldung/SEITE.md`, mit `nav: anmeldung`; sie erscheint dann von selbst unter dem Menüpunkt ([Details](REFERENZ.md#seitenkopf-und-überschriften)). Abschnitte der Seite beginnen mit `###`, Zwischenüberschriften mit `####`. Soll die Seite noch nicht erscheinen, `draft: true` in den Seitenkopf ([Verbergen](#seite-oder-bereich-verbergen-oder-freischalten)).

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
make bild BILD=~/Downloads/Foto.JPG ORDNER=programm/img
```

`ORDNER` ist der Ordner unter `static/`. Das verkleinert, entfernt Metadaten (z. B. GPS-Ort) und benennt die Datei nach den Regeln; den Namen übernimmt es aus der Datei, mit `NAME="Lageplan Foyer"` wird daraus `lageplan-foyer.jpg`. Am Ende steht, wie man das Bild in Markdown einbindet. Teamfotos und Sponsorenlogos gehen mit `make team` und `make logo`, die tragen sie gleich ein. Screenshots im Hochformat (etwa vom Handy) erscheinen so breit wie die Spalte und damit sehr hoch; besser um ein Bild im Querformat bitten. `make bilder` bringt alle Bilder in `static/` auf diesen Stand, `make bilder-ansehen` zeigt nur, was sich ändern würde. Grenzen je Ordner: [Bilder](REFERENZ.md#bilder).

## Nach der Konferenz

**Umschalten muss man nichts:** Ab dem Tag nach `konferenz_ende` zeigt die Website von selbst die Nachlese. Ansehen vorab: in `make vorschau` im Kasten „Test“ die Phase „nach“ wählen.

In `data/konferenz.yaml` unter `links:` die Adressen für `videos` (und gegebenenfalls `videos_tib`, `videos_youtube`, `tagungsband`) eintragen. Sie erscheinen nach Konferenzende automatisch auf der Programmseite; `tagungsband` leer heißt ohne Tagungsband.

Bis die Aufzeichnungen wirklich da sind, steht `videos_online: false`; die Website sagt dann „Die Aufzeichnungen erscheinen nach und nach“ und zeigt noch keinen Knopf „Vorträge ansehen“. Sind die Videos online, auf `true` setzen und veröffentlichen.

Für die Startseite außerdem, wenn vorhanden: `links.feedback` (Umfrage, zeigt die Karte „Feedback geben“) mit dem letzten Tag der Umfrage unter `fristen:` als `feedback_ende` (die Zeile steht schon da, nur das `#` vorn entfernen und das Datum eintragen; danach verschwindet die Karte von selbst) und `naechste_konferenz` (Termin und Ort des nächsten Jahres, zeigt die Karte „Nächste Konferenz“).

```yaml
videos_online: true
naechste_konferenz:
  text: "Die FOSSGIS-Konferenz JJJJ findet vom … in … statt."
  link: "https://www.beispiel.de/"
links:
  videos: "https://media.ccc.de/c/fossgis2027"
  feedback: "https://www.beispiel.de/umfrage"
  tagungsband: "https://www.beispiel.de/tagungsband-2027.pdf"
fristen:
  feedback_ende: "JJJJ-04-30"   # letzter Tag der Umfrage
```
