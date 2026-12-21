# Referenz zum Nachschlagen

Ergänzt die [LIESMICH](LIESMICH.md): alle Bausteine, Felder und Regeln im Detail. Für Einrichtung und Betrieb siehe [doku/betrieb.md](../doku/betrieb.md), für Änderungen an Aussehen und Werkzeugen [CONTRIBUTING.md](../CONTRIBUTING.md).

## Werte im Text

Damit eine Angabe nur in `data/konferenz.yaml` steht, schreibt man im Text `{{% wert "…" %}}`. Ein falscher Name bricht den Bau mit einer Meldung ab; `make pruefen` meldet Werte, die noch fest im Text stehen.

| Schreibweise | ergibt |
|---|---|
| `{{% wert "datum" %}}` | 9.–13. März 2027 |
| `{{% wert "beginn_text" %}}`, `{{% wert "ende_text" %}}` | 09.03.2027, 13.03.2027 |
| `{{% wert "shop_start_text" %}}` | Donnerstag, 07.01.2027 (steht nur der Monat fest: Januar 2027; im Text mit „ab“ davor) |
| `{{% wert "haupttage_text" %}}` | Mittwoch bis Freitag (die Tage mit `art: konferenz` in `woche`) |
| `{{% wert "ende_wochentag" %}}` | Samstag |
| `{{% wert "ende_kurz" %}}` | 13.03. |
| `{{% wert "woche_text" %}}` | Di Workshops, Mi–Fr Konferenz, Sa OSM-Samstag |
| `{{% wert "storno_tage" %}}` | 14 (kostenlos stornieren bis so viele Tage vor Konferenzbeginn) |
| `{{% wert "preis_vor_ort" %}}` | 385 € |
| `{{% wert "jahr" %}}` | 2027 |
| `[Ticketshop]({{% wert "links.shop" %}})` | Link auf den Ticketshop; ebenso `links.pretalx`, `links.sponsoring_pdf` … |

E-Mail-Adressen stehen unter `kontakt:` in `data/konferenz.yaml` (`orga`, `programm`, `helfen`) und kommen per Shortcode in den Text, nicht als `mailto:`:

| Schreibweise | ergibt |
|---|---|
| `{{< mail an="orga" >}}` | Link mit der Adresse als Text |
| `{{< mail an="orga" betreff="Rechnung_aendern" >}}` | ebenso, mit vorausgefülltem Betreff |
| `{{< mail an="programm" text="E-Mail an das Programmkomitee" >}}` | Link mit eigenem Text |

Die Adresse `orga` steht außerdem in der Fußzeile und bei einer Suche ohne Treffer (FAQ, Helfen).

Postadressen der Gebäude stehen unter `ort.gebaeude` in `data/konferenz.yaml` (Name, Straße, Postleitzahl; die Stadt ist `ort.name`). `{{< adresse >}}` setzt das erste Gebäude in den Text, `{{< adresse 2 >}}` das zweite. Dieselben Angaben bekommen Suchmaschinen in den strukturierten Daten der Startseite.

Gleicher Text an mehreren Stellen: Jede Angabe wird nur an einer Stelle gepflegt, darf aber auf mehreren Seiten erscheinen.

| Schreibweise | ergibt |
|---|---|
| `{{% baustein "gutschein-beitragende" %}}` | den Text aus `content/bausteine/gutschein-beitragende.md`; in der Datei steht oben, wo er erscheint. Neue Bausteine: eine Datei mehr in `content/bausteine/`, Seitenkopf wie bei den vorhandenen |
| `{{< formate >}}` | die Formate aus `data/formate.yaml` als aufklappbare Liste (CfP-Seite) |
| `{{% bildungszeit "anerkannt" %}}` | die Bundesländer mit diesem Stand aus `data/bildungszeit.yaml` als Liste, anerkannte mit Link zum Bescheid; ebenso `"beantragt"`, `"abgelehnt"`, `"kein_antrag"` |
| `{{% formate-mit-ticket %}}` | die Namen der Formate mit `ticket: "ja"`, z. B. „Vortrag, Vortrag mit Paper im Academic Track und Workshop“ |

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
- Zum Testen die Phase an die Adresse hängen: `http://localhost:1313/2027/anmeldung/?phase=shop`, ebenso `?cfp=offen` und `?heute=2027-03-10`. Das wirkt nur lokal (`make vorschau`) und in der Beta-Vorschau, nie auf der echten Website; `make pruefen` meldet einen Fehler, wenn es dort doch Code dafür gibt.
- Inhalt nur in einem Zeitraum nach den Fristen: `{{% zeitraum ab="voting_start" bis="voting_ende" %}} … {{% /zeitraum %}}`; außerdem `vor="voting_start"` (nur vorher), `nach="cfp_ende"` (erst danach) und `kasten="ja"` (mit Rahmen). Keine Überschriften hineinschreiben, sonst stehen sie auch verborgen unter „Auf dieser Seite“. Zum Testen `?heute=2026-11-05` an die Adresse hängen; das Datum gilt dann auch für Phase und CfP.
- Termine als Liste mit Datum vorn, vergangene als „vorbei“, laufende als „läuft“ markiert (Beispiel auf der CfP-Seite):
  ```
  {{< zeitleiste >}}
  vom cfp_start bis cfp_ende | Einreichen bei pretalx
  bis academic_fullpaper | Full Paper einreichen | Academic Track
  ab shop_start | Ticketverkauf
  {{< /zeitleiste >}}
  ```
  Je Zeile Zeitangabe (`vom … bis …`, `bis …`, `ab …`, `am …` mit Namen aus `fristen:`), `|`, Text und wahlweise `|` Für wen. Im Text gehen Links, aber keine Shortcodes.
- Einfacher: In `make vorschau` und in der Beta-Vorschau steht unten rechts der Kasten „Test“. Er schaltet Phase und Call for Participation um und kann ein anderes Datum vorgeben („auto“ heißt: nach dem heutigen Datum); die Auswahl bleibt beim Klicken durch die Seiten erhalten. Mit `make bauen` erscheint er nie.
- Quer zu den Phasen: Von `fristen.cfp_start` bis `fristen.cfp_ende` (beide mit Tag) zeigen Startseite und Ticketstatus zusätzlich „Vortrag einreichen“. Steht nur der Monat fest, erscheint nichts. Zum Testen `?cfp=offen` oder `?cfp=zu` an die Adresse hängen (auch zusammen mit `?phase=`).

## Worauf man in `data/konferenz.yaml` achten muss

Die Kommentare in der Datei erklären jedes Feld; `make pruefen` meldet Fehler mit Zeilennummer. Die erlaubten Felder stehen in `werkzeug/konferenz.schema.json`.

- **Preise:** leer oder fehlend erscheint als „–“ (gibt es nicht); `"0 €"` ist kostenlos.
- **`art: regulaer`** hat genau ein Ticket; sein Preis steht oben auf der Anmeldeseite und bei `{{% wert "preis_vor_ort" %}}`. **`art: ermaessigt`** hat höchstens eins.
- **`vor_ort_frei_waehlbar: true`** statt eines Preises ergibt „0–385 €“; die obere Grenze kommt aus dem regulären Ticket.
- **Links auf eine Stelle der Website** mit `seite:` und `anker:` statt `[Text](#marke)`. Dann prüft `make pruefen` das Ziel, und solange die Seite nicht veröffentlicht ist, erscheint der Text ohne Link.
- **Markdown** geht in allen Texten von `woche`, `tickets`, `leistungen` und `extras`, außer in Texten, die selbst ein Link werden, und im Menü.
- **`woche`:** ein Eintrag pro Programmtag mit `datum` („JJJJ-MM-TT“), nach Datum geordnet; der erste Tag ist `konferenz_beginn`, der letzte `konferenz_ende`, Tage ohne Programm dazwischen fehlen einfach. `art: konferenz` markiert die Tage mit Vorträgen (sonst `workshops` oder `community`). Gleiche `was` an aufeinanderfolgenden Tagen werden zu „Mi–Fr Konferenz“ zusammengefasst. `make pruefen` meldet ein Datum außerhalb der Konferenzwoche (meist noch vom Vorjahr).
- **`extras.wann`** mit Datum („Dienstag, 09.03.“): `make pruefen` meldet, wenn Wochentag oder Konferenzwoche nicht passen.
- **Termine aus dem Rahmenprogramm:** Ein Extra, das ein Termin ist (z. B. die Abendveranstaltung), hat in `extras` wie jedes Extra `name`, `preis` und `hinweis`, dazu `rahmenprogramm: ANKER` statt `wann`, `seite` und `anker`. Tag und Link kommen aus dem Termin in `data/rahmenprogramm.yaml`, Preis und Hinweis erscheinen dort auch beim Termin; ebenso erscheint ein Termin mit `hoehepunkt:` (true = Titel, sonst ein kurzer Text) von selbst unter „Die Konferenzwoche“ auf der Startseite beim richtigen Tag. Verschieben also nur im Rahmenprogramm, einen neuen Preis nur in `extras`.

**Tipp:** VS Code mit der Erweiterung „YAML“ (und andere Editoren mit YAML-Schemas) zeigt dank der ersten Zeile von `konferenz.yaml` schon beim Schreiben erlaubte Felder und Tippfehler an.

## Seitenkopf und Überschriften

Grundregeln (`title`, `description`, `nav`, `###`, `####`): [Aufgaben, Neue Seite](AUFGABEN.md#neue-seite). Ergänzend:

- `##` steht über mehreren Abschnitten und erscheint so, wie es in der Datei steht. Gibt es nur ein `##`, zeigt „Auf dieser Seite“ die `###`-Abschnitte, sonst die `##`.
- Eigene Sprungmarke: `#### Mit dem Auto {#anreise-auto}`.
- Unterseiten: Jede veröffentlichte Seite mit demselben `nav` wie ein Menüpunkt erscheint unter diesem Menüpunkt, sobald er aktiv ist, und in der Liste „Weitere Seiten zu …“ am Ende seiner Seite (mit `description`). Über ihrem Titel steht ein Verweis zurück auf den Bereich; „Zurück zu …“-Links im Text sind nicht nötig. Reihenfolge über `weight:` (kleiner zuerst), sonst nach Titel; kürzerer Menütext über `linkTitle:`.
- Datumsfelder wie `publishDate` oder `expiryDate` wirken nicht; freigeschaltet wird nur von Hand (`draft`).

## Sponsoren

Jeder Sponsor, Medienpartner, Veranstalter und Kooperationspartner ist genau eine Datei `content/sponsor/KURZNAME.md`. Die Felder erklärt `archetypes/sponsor.md`.

- **Stufen:** `Platin`, `Gold`, `Silber`, `Bronze`, `Medienpartner`, `Veranstalter`, `Kooperation`.
- **Logos** liegen in `static/img/s/` und heißen wie die Sponsorendatei (`img/s/beispiel-gmbh.png`); `make sponsor … LOGO=…` legt sie so an. Die Nummern vor älteren Logos (z. B. `204-…`, erste Ziffer die Stufe) stammen von der alten Website und haben keine Wirkung mehr: Stufe und Reihenfolge kommen nur aus `stufe:` und `weight:`. Neue Logos bekommen keine Nummer, vorhandene müssen nicht umbenannt werden.
- **Reihenfolge** (Startseite, Sponsorenseite, Seitenleiste, Blättern auf den Profilseiten): nach Stufe, innerhalb der Stufe nach `weight`, kleinere Zahl zuerst. `weight` ist freiwillig und zählt nur innerhalb der Stufe: Jede Stufe kann bei 10 beginnen, ein neuer Sponsor bekommt die nächste Zehnerzahl seiner Stufe oder eine Zahl dazwischen. Ohne `weight` (oder `weight: 0`) steht ein Sponsor hinter denen mit Zahl, nach Namen; bei gleicher Zahl entscheidet ebenfalls der Name. Die Tabelle „Ausstellung“ sortiert innerhalb der Stufe immer nach Namen.
- **Listen mit zwei Feldern** (`links`, `social`, `jobs`): beide ausfüllen oder beide leer lassen; für jeden weiteren Eintrag die zwei Zeilen kopieren.
- **Für alle ausblenden:** `sponsoren_zeigen:` in `data/konferenz.yaml` schaltet Platin in der Seitenleiste, Stellen, Open Source, Vorträge und Stand für alle Sponsoren aus (`false`), auch bei `aktiv: true`; `make pruefen` nennt, was dadurch fehlt. Die Jobbörse zeigt ihre Stellen unabhängig davon (ADR 0063).
- **Wo ein Sponsor erscheint:** Startseite (Logo, Größe nach Stufe), Seitenleiste (nur Platin), Sponsorenseite (Logo; in der Tabelle mit Standnummer). Die Profilseite zeigt Logo, Stufe, Kontakt, „Auf der FOSSGIS“ (Stand, Vorträge, Stellen) und das Blättern in der Reihenfolge oben.
- **Veranstalter und Kooperationspartner** stehen auf der Startseite direkt nach der Einleitung („Wer die Konferenz ausrichtet“). Der Satz darüber ist `veranstalter` in `data/konferenz.yaml`, die Fußzeile `veranstalter_kurz`; die Kooperationspartner hängt die Website selbst an.
- **Ohne eigene Profilseite** (meist Medienpartner, Veranstalter, Kooperationspartner): `build: render: never`, siehe [Aufgaben](AUFGABEN.md#medienpartner-veranstalter-oder-kooperationspartner-aufnehmen).

**Die Sponsorenseite** (`content/sponsor/_index.md`, Adresse `/sponsoren/`) richtet sich an Firmen; Pakete und Preise stehen nur in der Broschüre (`links.sponsoring_pdf`). Drei Bausteine:

- `{{< ausstellung >}}`: alle Sponsoren von Platin bis Bronze (andere Stufen nur mit `stand:`), nach Stufe, mit Standnummer und Link zur Profilseite. Laut Broschüre gibt es einen Stand nur ab Silber; `make pruefen` warnt bei Bronze mit Standnummer.
- `{{< stellen >}}`: alle Stellenangebote, nach Firmennamen.
- `{{< sponsorlogos >}}`: die Logos nach Stufe, wie auf der Startseite.

`make pruefen` meldet unbekannte Felder, eine falsche Stufe, ein fehlendes Logo, eine `weight`, die keine ganze Zahl ist, Links ohne `https://`, falsch geformte Listen und aktive Vorträge, die nicht mehr im Fahrplan stehen.

## Bilder

Bilder liegen in `static/`. Regeln (geprüft von `make pruefen`):

| Ordner | längste Seite | Dateigröße |
|---|---|---|
| `static/team/img/` | 600 px | 300 KB |
| `static/img/s/` (Sponsorenlogos) | 1200 px | 300 KB |
| alles andere | 2000 px | 300 KB |

Darüber warnt `make pruefen`; ein Fehler ist es ab 1000 KB oder doppelter Seitenlänge.

Dateinamen nur mit Kleinbuchstaben, Ziffern und Bindestrichen. Fotos als JPEG, Logos und Grafiken mit Schrift als PNG. `make bild` (ein neues Bild) und `make bilder` (alle in `static/`) erledigen das; `make bilder-ansehen` zeigt nur, was sich ändern würde. Breite und Höhe trägt die Website selbst ins HTML ein.

## Was `make pruefen` prüft

- **Bau:** Hugo baut ohne Warnung; die Hugo-Version passt zu `.hugo-version`.
- **Regeln:** Felder in `data/` und im Seitenkopf (Pflichtfelder, Tippfehler, Datumsformat), doppelte Felder, Dateinamen, Menü und Seiten, Sponsoren mit Logo und Profilseite, Fristen (auch ihre Reihenfolge: Call for Participation vor Voting vor Benachrichtigung), Freischalten nur von Hand.
- **Doppelte Angaben:** Werte aus `konferenz.yaml`, die noch fest im Text stehen; Jahr in `hugo.toml`, Ordnername und Datumsangaben passen zusammen.
- **Links:** alle internen Links, Sprungmarken und Bilder; kein `target="_blank"`.
- **Überschriften:** Die erste Überschrift wiederholt nicht den Seitentitel.
- **Barrierefreiheit:** Alternativtexte, Überschriftenebenen, Linktexte, Link „Zum Inhalt“, Titel von Einbettungen, Sprache.
- **Mit Chromium zusätzlich:** jede Seite bei 320 und 375 px Breite und im Querformat (nichts steht seitlich über, Inhalt beginnt oben), Farbkontrast (WCAG AA) hell und im Dunkelmodus, mitlaufende Kopfzeile im Hochformat (Knopf sichtbar, Sprungziele frei), Tippziele mindestens 24 px, Schriftgrößen und Farben auf den fertigen Seiten.
- **Testmodus:** Auf der echten Website wertet keine Seite URL-Parameter aus (`?phase=`, `?cfp=`, `?heute=` nur lokal und in der Beta).
- **E-Mail:** Adressen aus `kontakt:` dürfen nicht fest im Text stehen, nur über `{{< mail >}}`.
- **Kalender:** die Kalenderdatei des Rahmenprogramms (Zeilenform, Pflichtangaben je Termin, keine doppelten Termine).
- **Ohne Netz** (ADR 0058): `make pruefen` lädt nichts aus dem Internet und meldet einen Fehler, wenn eine Vorlage beim Bau etwas aus dem Netz laden würde. Den Abgleich mit pretalx (Einreichungsarten und Standarddauer gegen `data/formate.yaml`, CfP-Text gegen die CfP-Seite der Website) macht `make pretalx-abgleich`.
- **Bildungszeit:** jedes Bundesland genau einmal, nur bekannte Status, Bescheid vorhanden und nur bei „anerkannt“.
- **Sponsorentexte:** Warnung, wenn noch der Platzhalter der Vorlage dasteht oder der Text länger ist als für die Stufe vorgesehen (Platin 2000, Gold 1050, Silber 700, Bronze 300 Zeichen mit Leerzeichen, ohne Markdown-Zeichen und Link-Adressen; `SPONSOR_TEXT_LAENGE` in `werkzeug/pruefung/basis.py`).
- **Hinweise:** wo noch das Vorjahr steht, offene Entwürfe, unbenutzte Dateien in `static/`.

Fremde Widgets und Videos stehen in `<div class="einbettung"> … </div>`, sonst verbreitern sie die Seite.

Laden darf die Website nur von den Diensten in `FREMDE_HOSTS` in `werkzeug/pruefung/basis.py` (pretalx, pretix, uMap, files.fossgis.de); jeder lädt dabei die IP-Adresse der Besuchenden mit. Ein Video, Bild oder Skript von woanders meldet `make pruefen` als Fehler. Soll ein neuer Dienst dazukommen, muss er vorher in die Datenschutzerklärung; dann den Host in `FREMDE_HOSTS` eintragen. Links auf andere Seiten sind davon nicht betroffen.

Karten (z. B. uMap) kommen über `{{< karte titel="Karte mit den Konferenzorten" adresse="https://…" >}}` in den Text. Die Karte lädt erst, wenn jemand auf „Karte hier anzeigen“ klickt; bis dahin erfährt der fremde Dienst nichts. Als `adresse` die Adresse nehmen, die der Dienst zum Teilen anbietet.
