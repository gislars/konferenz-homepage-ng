# Referenz

Zum Nachschlagen: Shortcodes, Felder, Prüfregeln. Pfade beziehen sich auf den Jahrgangsordner; Begriffe im [Glossar](LIESMICH.md#glossar).

## Werte im Text

Angaben aus `data/konferenz.yaml` kommen per Shortcode in den Text. Ein falscher Name bricht den Bau mit einer Meldung ab.

| Schreibweise | ergibt (Beispiel) |
|---|---|
| `{{% wert "datum" %}}` | 9.–13. März 2027 |
| `{{% wert "beginn_text" %}}`, `"ende_text"` | 09.03.2027, 13.03.2027 |
| `{{% wert "shop_start_text" %}}` | Donnerstag, 07.01.2027 (oder nur „Januar 2027“) |
| `{{% wert "haupttage_text" %}}` | Mittwoch bis Freitag |
| `{{% wert "woche_text" %}}` | Di Workshops, Mi–Fr Konferenz, Sa OSM-Samstag |
| `{{% wert "preis_vor_ort" %}}` | 385 € |
| `{{% wert "ende_wochentag" %}}`, `"ende_kurz"`, `"storno_tage"`, `"jahr"` | Samstag, 13.03., 14, 2027 |
| `[Ticketshop]({{% wert "links.shop" %}})` | Link; ebenso alle Namen unter `links:` |
| `{{< mail an="orga" >}}` | E-Mail-Link aus `kontakt:`; dazu `betreff="…"` oder `text="…"` |
| `{{< adresse >}}`, `{{< adresse 2 >}}` | Postadresse des ersten bzw. zweiten Gebäudes aus `ort.gebaeude` |
| `{{% baustein "NAME" %}}` | Textbaustein aus `content/bausteine/NAME.md` |
| `{{< bildungszeit >}}` | Tabelle aller Bundesländer mit Stand, Bescheid und Antragsfrist aus `data/bildungszeit.yaml` |
| `{{< bildungszeit-karte >}}` | Deutschlandkarte, gefärbt nach dem Stand der Bildungszeit, mit Kompass am Konferenzort (`ort.breite`, `ort.laenge`) |
| `{{% formate-mit-ticket %}}` | Namen der Formate mit `ticket: "ja"` |
| `{{< karte titel="…" adresse="https://…" >}}` | Karte (z. B. uMap), lädt erst nach Klick |

Diese Shortcodes stehen schon an ihrer Stelle und holen alles aus `data/`; nicht ändern, höchstens verschieben: `preise`, `extras`, `ticketshop`, `ausgebucht` (Anmeldung), `rahmenprogramm`, `exkursionen`, `nachlese`, `formate`, `ausstellung`, `stellen`, `sponsorlogos`, `sponsoren-zeigen`.

## Fristen im Text

`{{% frist "NAME" %}}` kennt alle Namen unter `fristen:` sowie `shop_start`, `konferenz_beginn`, `konferenz_ende`, `storno_ende`.

| im Text | nur Monat | mit Tag |
|---|---|---|
| `bis {{% frist "cfp_ende" %}}` | bis November 2026 | bis 1. November 2026 |
| `{{% frist "infos_teilnehmende" "am" %}}` | im März 2027 | am 4. März 2027 |
| `{{% frist "infos_teilnehmende" "Am" %}}` | Im März 2027 | Am 4. März 2027 |

Keine Wörter wie „Anfang“ oder „bis zum“ davor; sie passen nicht zu beiden Formen.

## Phasen

| Phase | Zeitraum |
|---|---|
| `vor` | bis `shop_start` |
| `shop` | Ticketverkauf bis zum Tag vor der Konferenz |
| `woche` | `konferenz_beginn` bis `konferenz_ende` |
| `nach` | danach |

- Text nur in Phasen: `{{% phase "shop" "woche" %}} … {{% /phase %}}`.
- Text nur in einem Zeitraum: `{{% zeitraum ab="voting_start" bis="voting_ende" %}} … {{% /zeitraum %}}`, auch `vor=` oder `nach=`.
- In `phase` und `zeitraum` keine Überschriften (`##`, `###`) schreiben, sonst bricht der Bau ab; die Überschrift davor setzen.
- Von `cfp_start` bis `cfp_ende` (beide mit Tag) zeigt die Startseite zusätzlich „Vortrag einreichen“.
- Testen: In `make vorschau` und der Beta-Vorschau schaltet der Kasten „Test“ unten rechts Phase, Call for Participation und Datum um.

## Worauf man in `data/konferenz.yaml` achten muss

- **Preise** in Anführungszeichen; leer erscheint als „–“, `"0 €"` als kostenlos.
- **Tickets:** genau eines mit `art: regulaer` (sein Preis ist `preis_vor_ort`), höchstens eines mit `art: ermaessigt`.
- **Links auf eigene Seiten** mit `seite:` und `anker:` statt einer Adresse; dann prüft `make pruefen` das Ziel.
- **`woche`:** ein Eintrag je Programmtag mit `datum`, nach Datum geordnet; `art: konferenz` für Vortragstage, sonst `workshops` oder `community`.

## Sponsoren

- **Stufen:** `Platin`, `Gold`, `Silber`, `Bronze`, `Medienpartner`, `Veranstalter`, `Kooperation`.
- **Reihenfolge:** nach Stufe, darin nach `weight` (kleiner zuerst, z. B. 10, 20, 30), ohne `weight` nach Namen.
- **Textlänge** (Zeichen ohne Markdown): Platin 2000, Gold 1050, Silber 700, Bronze 300.
- **Logo:** `static/img/s/KURZNAME.png`, heißt wie die Sponsorendatei.
- **Listen** (`links`, `social`, `jobs`): je Eintrag beide Felder füllen oder beide leer lassen.
- **Für alle ausblenden:** `sponsoren_zeigen:` in `data/konferenz.yaml` (Platin in der Seitenleiste, Stellen, Open Source, Vorträge, Stand).
- **Stand** gibt es laut Broschüre erst ab Silber.

## Bilder

| Ordner | längste Seite |
|---|---|
| `static/team/img/` | 600 px |
| `static/img/s/` | 1200 px |
| alles andere | 2000 px |

Höchstens 300 KB; Dateinamen nur mit Kleinbuchstaben, Ziffern, Bindestrichen. Fotos als JPEG, Logos als PNG oder SVG. `make bild` und `make bilder` erledigen das.

## Was `make pruefen` prüft

Jede Meldung nennt den Namen der Regel. Meldungen zu Handy, Kontrast und Gestaltung betreffen das Aussehen: an die Entwicklung weitergeben.

| Thema | Regeln |
|---|---|
| Bau | `hugo`, `bauen` |
| Felder in `data/` und im Seitenkopf | `daten`, `kopfdaten`, `doppelt-feld`, `dateiname`, `menue`, `fristen`, `tickets`, `woche`, `extras`, `formate`, `team`, `rahmenprogramm`, `hinweise`, `jobboerse`, `bildungszeit` |
| Angaben fest im Text statt per Shortcode | `doppelt`, `jahr`, `mail` |
| Freischalten, Entwürfe | `freischalten`, `entwurf` |
| Links, Überschriften | `link`, `sprunglink`, `neuer-tab`, `ueberschriften`, `ueberschrift` |
| Barrierefreiheit, HTML | `alt-text`, `linktext`, `vorlesen`, `html` (auch zerschnittenes HTML, z. B. durch Überschriften in Shortcodes) |
| Aussehen (nur mit Chromium) | `handy`, `kontrast`, `tippziel`, `gestaltung`, `bild`, `chromium` |
| Sponsoren | `sponsor` |
| Fremde Dienste (nur pretalx, pretix, uMap, files.fossgis.de) | `fremd`, `einbettung`, `offline` |
| Sonstiges | `kalender`, `suchmaschine` (`description` fehlt), `testmodus`, `vorjahr`, `unbenutzt`, `personendaten` |

`make pruefen` geht nie ins Internet; den Abgleich mit pretalx macht `make pretalx-abgleich` (Regel `pretalx`).
