# Aufgaben

Eine kurze Anleitung je Aufgabe. Pfade beziehen sich auf den Jahrgangsordner (z. B. `2027`); Wörter in Großbuchstaben sind Platzhalter. Nach jeder Änderung: `make pruefen`.

**Texte:** [Text und Links](#text-und-links) · [FAQ](#faq-frage-ergänzen) · [Standort, Hotels](#standort-hotels-und-karte) · [Programm](#programmseite-und-livestream) · [Helfen](#seite-helfen) · [Neue Seite](#neue-seite) · [Verbergen, freischalten](#seite-verbergen-oder-freischalten) · [Bild, PDF](#bild-oder-pdf-hinzufügen)
**Daten:** [Eckdaten](#eckdaten-und-werte-im-text) · [Frist](#frist-eintragen-oder-ändern) · [Tickets](#ticketverkauf-und-anmeldeseite) · [Rahmenprogramm](#rahmenprogramm-und-exkursionen) · [Hinweis](#hinweis-in-der-seitenleiste) · [Team](#team) · [Bildungszeit](#bildungszeit) · [Nach der Konferenz](#nach-der-konferenz)
**Sponsoren:** [aufnehmen](#sponsor-aufnehmen) · [ändern](#sponsor-ändern-oder-entfernen) · [Vorträge](#vorträge-von-sponsoren-zuordnen) · [Open Source](#open-source-engagement-eines-sponsors-zeigen)
**Call for Participation:** [pretalx abgleichen](#call-for-participation-und-pretalx-abgleichen)

## Text und Links

Texte sind Markdown. Die Datei zur Adresse: `/standort/` = `content/standort.md`, `/rahmenprogramm/` = `content/rahmenprogramm/_index.md`.

```markdown
### Anreise                                    ← Abschnitt, erscheint unter „Auf dieser Seite“
Mehr auf der [Anmeldeseite](/anmeldung/#Extras).   ← interner Link ohne Jahreszahl
![Lageplan mit dem Foyer](/programm/img/lageplan.png) ← Beschreibung ist Pflicht
Fragen an {{< mail an="orga" >}}.              ← E-Mail-Adressen nur so
```

Anrede: Sie (nur die Seite Helfen duzt). Aufklappbarer Eintrag: `{{< frage "Titel" >}} … {{< /frage >}}`.

## FAQ-Frage ergänzen

In `content/faq.md` ist `##` ein Thema und `###` eine Frage, darunter die Antwort. Suche und Aufklappen entstehen automatisch.

```markdown
### Wo kann ich mein Gepäck lassen?

An der Garderobe, siehe [Vor Ort](/standort/#garderobe).
```

## Standort, Hotels und Karte

Alles in `content/standort.md`: Konferenzort, Vor Ort, Anreise, Unterkünfte. Ein Hotel ist eine Zeile in der passenden Liste:

```markdown
- [Hotel Beispiel](https://www.beispiel.de/)
```

Die Karte oben auf der Seite ist der Shortcode `{{< karte … >}}`; bei `adresse` die Teilen-Adresse von uMap eintragen. Postadressen der Gebäude stehen in `data/konferenz.yaml` unter `ort.gebaeude`.

## Programmseite und Livestream

Den Fahrplan pflegt das Programmkomitee in pretalx; die Website zeigt ihn nur an. In `content/programm/_index.md` stehen nur Einleitung und Links, das pretalx-Widget darin nicht ändern. Was vor Ort und online im Ticket enthalten ist (z. B. Livestream), steht in `data/konferenz.yaml` unter `leistungen`:

```yaml
  - text: "Vorträge"
    vor_ort: "im audiMAX und als Livestream"   # true = ✓, false = –, Text steht so in der Zelle
    online: "als Livestream"
```

## Seite Helfen

Text in `content/helfen.md`. Termine stehen unter `fristen:` (`helfen_registrierung`, `helfen_einfuehrungen`), Links unter `links:` (`helfersystem`, `helferchat`), beide in `data/konferenz.yaml`.

## Neue Seite

```markdown
---
title: "Barrierefreiheit"
description: "Ein Satz für Suchmaschinen, 40 bis 160 Zeichen."
nav: standort
---
```

`nav` ordnet die Seite einem Menüpunkt zu; sie erscheint dort als Unterseite. Eigener Menüpunkt: in `data/konferenz.yaml` unter `menue:` ergänzen. Seite entfernen: Datei löschen.

Die Texte der Karten auf der Startseite (Teilnehmen, Fahrplan, Vor Ort, Danke …) stehen im Seitenkopf von `content/_index.md` unter `karten:`. Ein Suchfeld über aufklappbaren Einträgen bekommt eine Seite mit `suche:` im Seitenkopf (Beispiel: `content/helfen.md`).

## Seite verbergen oder freischalten

- Seite verbergen: `draft: true` in den Seitenkopf. Freischalten: Zeile löschen.
- Bereich mit Unterseiten: im `_index.md` `cascade:` und darunter eingerückt `draft: true`.
- Absatz vorbereiten: zwischen `{{< entwurf >}}` und `{{< /entwurf >}}`.

Verborgenes ansehen: `make vorschau-entwuerfe`.

## Bild oder PDF hinzufügen

```bash
make bild BILD=~/Downloads/Foto.JPG ORDNER=programm/img
```

Das verkleinert, entfernt Metadaten und zeigt am Ende die Zeile für Markdown. PDFs nach `static/data/` kopieren (Name nur mit Kleinbuchstaben, Ziffern, Bindestrichen) und als `/data/NAME.pdf` verlinken.

## Eckdaten und Werte im Text

Datum, Ort, Preise und Links stehen nur in `data/konferenz.yaml`. Im Text: `{{% wert "datum" %}}` oder `[Ticketshop]({{% wert "links.shop" %}})`. Alle Namen: [Referenz](REFERENZ.md#werte-im-text).

## Frist eintragen oder ändern

In `data/konferenz.yaml` unter `fristen:`, als `"JJJJ-MM-TT"` oder nur `"JJJJ-MM"`. Im Text: `bis {{% frist "cfp_ende" %}}`. Ein Datum nie fest in den Text schreiben. Wird der Call for Participation verlängert, auch pretalx anpassen ([unten](#call-for-participation-und-pretalx-abgleichen)).

## Ticketverkauf und Anmeldeseite

- **Ticketstart:** `shop_start`; erst nur der Monat, mit dem Tag schaltet die Website um. Am Starttag selbst steht dort „öffnet im Laufe des Tages“, ab dem Folgetag „Ticketshop offen“. Verschiebt sich der Start, `shop_start` ändern.
- **Vor Ort ausgebucht:** `vor_ort_ausgebucht: true`.
- **Preise, Leistungen, Extras:** `tickets`, `leistungen`, `extras` in `data/konferenz.yaml`; Preise in Anführungszeichen:

  ```yaml
    - name: Ermäßigt
      art: ermaessigt
      hinweis: "Studierende, Azubis (mit Nachweis)"
      vor_ort: "140 €"      # leer = „–“, "0 €" = kostenlos
      online: "30 €"
  ```

- **Text nur in einer Phase:** `{{% phase "shop" %}} … {{% /phase %}}`.

## Rahmenprogramm und Exkursionen

In `data/rahmenprogramm.yaml`, ein Block je Termin:

```yaml
- titel: "Mapathon"
  anker: mapathon               # nie ändern, andere Seiten verlinken darauf
  termine: ["2027-03-11 17:00"]
  text: |
    Beschreibung in Markdown.
```

- Absagen: `abgesagt: true`. Entfernen: Block löschen.
- Exkursion: zusätzlich `exkursion:` mit `treffpunkt` und `anmeldung`.
- Beim Ticketkauf dazubuchbar: in `konferenz.yaml` unter `extras:` mit `rahmenprogramm: ANKER`.
- Auf der Startseite hervorheben: `hoehepunkt: true` (nur für wenige Termine).

## Hinweis in der Seitenleiste

Ein Eintrag in `data/hinweise.yaml`. Er erscheint von selbst, entweder zwischen `ab` und `bis` oder in einer `phase`; ohne beides bis Konferenzende. Ausblenden: Eintrag löschen oder mit `#` auskommentieren.

## Team

```bash
make team NAME="Vorname Nachname" ROLLE="Programmkomitee" FOTO=~/Downloads/foto.jpg
```

Ohne `ROLLE` tauscht der Befehl nur das Foto. Reihenfolge und Entfernen von Hand in `data/team.yaml`.

## Bildungszeit

```bash
make bildungszeit LAND=Thüringen BESCHEID=~/Downloads/bescheid.pdf
make bildungszeit LAND=Hessen STATUS=beantragt     # oder abgelehnt, kein_antrag, leer
```

Karte und Tabelle auf der Seite richten sich danach von selbst. Die Antragsfrist beim Arbeitgeber steht je Bundesland als `frist_wochen` in `data/bildungszeit.yaml`; das Datum rechnet die Website aus. Die Erklärungen zu den Ständen und die Zahl der Tage stehen als Text in `content/anmeldung/bildungszeit.md`.

## Nach der Konferenz

Die Website schaltet am Tag nach `konferenz_ende` selbst um. In `data/konferenz.yaml` eintragen: `links.videos`, `links.tagungsband`, `links.feedback` mit `fristen.feedback_ende` und `naechste_konferenz`. Sind die Videos wirklich online: `videos_online: true`.

## Sponsor aufnehmen

```bash
make sponsor NAME="Beispiel GmbH" LOGO=~/Downloads/logo.png
```

Das legt `content/sponsor/beispiel-gmbh.md` mit Logo an. Dort mindestens `stufe` und `website` ausfüllen, darunter den Text. Nur vorhandene Zeilen ausfüllen, keine neuen schreiben; leere Felder stehen lassen.

Medienpartner, Veranstalter, Kooperationspartner ohne Profilseite: ebenso anlegen, `stufe` setzen und im Seitenkopf ergänzen:

```yaml
stufe: "Medienpartner"
build:
  render: never
```

## Sponsor ändern oder entfernen

Alles im Seitenkopf von `content/sponsor/KURZNAME.md`, z. B.:

```yaml
stufe: "Gold"
stand: "12"
jobs:
- titel: "GIS-Entwickler:in (m/w/d)"
  url: "https://www.beispiel.de/jobs/"
- titel: "Werkstudent:in GIS"            # weitere Stelle: die zwei Zeilen kopieren
  url: "https://www.beispiel.de/jobs/2"
```

Ebenso `weight` (Reihenfolge), `social`, `links`. Logo tauschen: `make logo KURZ=KURZNAME LOGO=~/Downloads/neu.png`. Entfernen: Datei und Logo löschen. Für alle auf einmal ausblenden (z. B. Stände): `sponsoren_zeigen:` in `data/konferenz.yaml`.

## Vorträge von Sponsoren zuordnen

1. `make fahrplan` (braucht Internet) schlägt Vorträge aus pretalx vor, mit `aktiv: false`.
2. Jeden Vorschlag prüfen; die Begründung zeigt das Terminal (`make fahrplan-ansehen`). Passt er: `aktiv: true`. In beiden Fällen den Kommentar `# Vorschlag…` löschen.
3. Nach Änderungen im Fahrplan: `make fahrplan DOWNLOAD=1`.

## Open-Source-Engagement eines Sponsors zeigen

`make dienstleister` (braucht Internet) schlägt Projekte aus der Dienstleisterliste des FOSSGIS e.V. vor, mit `aktiv: false`. Prüfen und bei Passen `aktiv: true` setzen. Aktualisieren: `make dienstleister DOWNLOAD=1`.

## Call for Participation und pretalx abgleichen

Den Text nur auf der Website ändern (`content/callforpapers.md`, Formate in `data/formate.yaml`). Dann `make pretalx-text` und den Inhalt von `pretalx-cfp.md` in pretalx unter Einstellungen → Call for Participation → Text einfügen. Neue Formate auch in pretalx anlegen. Vergleichen: `make pretalx-abgleich`.
