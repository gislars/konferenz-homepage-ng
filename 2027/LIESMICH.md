# Konferenz-Website: Anleitung für das Orgateam

Diese Anleitung ist für alle, die Inhalte der Konferenz-Website ändern oder ergänzen: Texte, Termine, Sponsoren, FAQ. Vorwissen zu Hugo oder Git ist nicht nötig; die Begriffe stehen im [Glossar](#glossar). In Befehlen und Dateinamen sind Wörter in Großbuchstaben Platzhalter, die man durch den passenden Wert ersetzt, z. B. `content/sponsor/KURZNAME.md` → `content/sponsor/beispiel.md`.

- **Aufgaben Schritt für Schritt, mit Beispielen:** [AUFGABEN.md](AUFGABEN.md)
- **Nachschlagen** (alle Bausteine, Felder, Prüfregeln, Bildregeln): [REFERENZ.md](REFERENZ.md)
- **Einrichtung und Betrieb** (Veröffentlichen, neues Jahr, Hugo-Version, Vorschau auf GitHub): [doku/betrieb.md](../doku/betrieb.md)
- **Warum etwas so ist:** [doku/entscheidungen/](../doku/entscheidungen/README.md); **was noch offen ist:** [OFFENE-FRAGEN.md](OFFENE-FRAGEN.md)
- **Fragen:** an das Orgateam, konferenz-orga@fossgis.de, oder direkt im Pull Request

## So ist die Website aufgebaut

Texte stehen als Markdown-Dateien in `content/`, Eckdaten wie Datum, Preise, Fristen und Menü in `data/konferenz.yaml`. Das Programm Hugo baut daraus die fertigen HTML-Seiten. Jede Angabe steht nur an einer Stelle; im Text steht dafür ein Baustein wie `{{% wert "datum" %}}`. Was vor dem Ticketverkauf, im Verkauf, in der Konferenzwoche oder danach erscheint, schaltet die Seite selbst nach Datum um.

Jeder Jahrgang hat einen eigenen Ordner (`2027`, `2028`, …). Alle Befehle laufen in diesem Ordner; `make` ohne Ziel zeigt die Übersicht.

## So läuft eine Änderung

Niemand ändert die Website direkt. Jede Änderung durchläuft diese Schritte:

1. **Ändern:** kleine Textänderungen direkt auf GitHub im Browser, alles andere am eigenen Rechner (einmal [einrichten](#einmal-einrichten), dann wie unter [Erste Änderung Schritt für Schritt](#erste-änderung-schritt-für-schritt)). Wer keine Schreibrechte hat, arbeitet in einem eigenen Fork.
2. **Pull Request stellen:** Damit schlägt man die Änderung auf GitHub vor.
3. **Automatisch prüfen lassen:** GitHub prüft den Pull Request mit denselben Regeln wie `make pruefen` und baut eine Vorschau der Website mit der Änderung. Nach 2–3 Minuten erscheint im Pull Request ein grüner Haken (oder ein rotes Kreuz) und ein Kommentar mit dem Link zu dieser Vorschau.
4. **Übernehmen:** Ist der Haken grün und passt die Vorschau, mergt das Orgateam den Pull Request.
5. **Veröffentlichen:** siehe nächster Abschnitt.

### Wann ist die Änderung live?

- Nach dem Merge zeigt die **Beta-Vorschau** auf GitHub den neuen Stand (oben mit der Leiste „Beta-Entwicklung“).
- Die **echte Website** ändert sich erst, wenn das Orgateam sie neu baut und auf den Server lädt ([Veröffentlichen](../doku/betrieb.md#veröffentlichen)). Es gibt keine Zeitsteuerung: Wer etwas freischaltet, sagt Bescheid.

## Einmal einrichten

Für Linux (Ubuntu, Debian).

1. Ein Konto auf GitHub anlegen und beim Orgateam Schreibrechte erfragen (sonst einen Fork anlegen).
2. Programme installieren (unter Debian heißt das letzte Paket `chromium`):

   ```bash
   sudo apt install git make curl python3-yaml python3-pil chromium-browser
   ```

3. Git einmal sagen, wer man ist (eigenen Namen und eigene Adresse einsetzen), und bei GitHub anmelden (mit der GitHub-CLI `gh` oder per SSH-Schlüssel laut GitHub-Hilfe):

   ```bash
   git config --global user.name "Vorname Nachname"
   git config --global user.email "info@beispiel.de"
   gh auth login
   ```

4. Repository holen und Hugo in der passenden Version installieren (ORGANISATION und REPOSITORY durch die Angaben auf GitHub ersetzen):

   ```bash
   git clone https://github.com/ORGANISATION/REPOSITORY.git
   cd REPOSITORY/2027
   make hugo-installieren && hash -r
   make pruefen                         # sollte „0 Fehler“ melden
   ```

   Findet `make hugo-version` Hugo danach nicht, einmal ab- und wieder anmelden (der Ordner `~/.local/bin` kommt erst dann in den Suchpfad).

Chromium braucht nur die Prüfung von Handy-Ansicht, Kontrast und Tippzielen; ohne Chromium lässt `make pruefen` sie mit Hinweis aus. Auf GitHub läuft immer die volle Prüfung.

## Erste Änderung Schritt für Schritt

Beispiel: in der FAQ einen Satz ergänzen. Jede weitere Änderung läuft genauso; nur Branch-Name und Datei ändern sich.

1. Neuesten Stand holen und einen eigenen Branch anlegen (Name frei wählbar, ohne Leerzeichen):

   ```bash
   git switch main && git pull
   git switch -c faq-ergaenzt
   ```

   Ergebnis: Git meldet, dass es zum neuen Branch gewechselt hat.
2. Vorschau starten: `make vorschau`. Ergebnis: Unter http://localhost:1313/2027/faq/ erscheint die FAQ. Das Terminal bleibt belegt, bis man die Vorschau mit Strg+C beendet.
3. `content/faq.md` in einem Editor öffnen, unter einer Frage einen Satz ergänzen, speichern. Ergebnis: Die Vorschau zeigt den Satz nach wenigen Sekunden.
4. In einem zweiten Terminal, ebenfalls im Ordner `2027`: `make pruefen`. Ergebnis: Die letzte Zeile meldet „0 Fehler“. Sonst hilft [Wenn etwas nicht klappt](#wenn-etwas-nicht-klappt).
5. Änderung festhalten und zu GitHub schicken:

   ```bash
   git add -A && git commit -m "FAQ ergänzt"
   git push -u origin faq-ergaenzt
   ```

   Ergebnis: Git zeigt einen Link, um auf GitHub einen Pull Request anzulegen.
6. Den Link öffnen, in einem Satz beschreiben, was sich ändert, und „Create pull request“ klicken. Ergebnis: Nach 2–3 Minuten stehen dort ein grüner Haken und ein Kommentar mit dem Link zur Vorschau.
7. Vorschau ansehen. Passt alles, mergt das Orgateam. Für die nächste Änderung wieder bei Schritt 1 beginnen.

## Was ändere ich wo?

Texte liegen in `content/SEITE.md`, bei Bereichen mit Unterseiten in `content/BEREICH/_index.md` (z. B. `content/anmeldung/_index.md`), die Startseite in `content/_index.md`. Die Adresse zeigt die Datei: `/standort/` ist `content/standort.md` ([mehr](AUFGABEN.md#text-ändern-verlinken-bild-einfügen)).

| Ich will … | Datei | Anleitung |
|---|---|---|
| herausfinden, in welcher Datei ein Text steht (z. B. für einen Tippfehler) | `make finden TEXT="ein paar Wörter"` | [Welche Datei?](AUFGABEN.md#text-ändern-verlinken-bild-einfügen) |
| einen Text ändern, einen Link oder ein Bild einfügen | `content/…` | [Text](AUFGABEN.md#text-ändern-verlinken-bild-einfügen) |
| eine App vorstellen | `content/programm/apps.md`, Bild mit `make bild BILD=… ORDNER=programm/img` | [Bild hinzufügen](AUFGABEN.md#bild-hinzufügen) |
| eine Datei (PDF) zum Herunterladen anbieten | `static/data/` | [Datei zum Herunterladen](AUFGABEN.md#datei-zum-herunterladen-pdf) |
| ein Bundesland bei der Bildungszeit eintragen (anerkannt mit Bescheid, beantragt, abgelehnt) | `make bildungszeit LAND=… BESCHEID=…` | [Bildungszeit](AUFGABEN.md#bildungszeit) |
| eine FAQ-Frage ergänzen oder ändern | `content/faq.md` | [FAQ](AUFGABEN.md#faq-frage-ergänzen) |
| eine Frist eintragen oder ändern | `data/konferenz.yaml`, `fristen:` | [Fristen](AUFGABEN.md#frist-eintragen-oder-ändern) |
| einen Sponsor aufnehmen | `make sponsor NAME="Firmenname" LOGO=Logodatei` | [Sponsor aufnehmen](AUFGABEN.md#sponsor-aufnehmen) |
| einen Medienpartner, Veranstalter oder Kooperationspartner aufnehmen | `content/sponsor/KURZNAME.md` | [Partner aufnehmen](AUFGABEN.md#medienpartner-veranstalter-oder-kooperationspartner-aufnehmen) |
| Stufe, Reihenfolge, Logo, Text, Links, Stand oder Stellen eines Sponsors ändern, Sponsor entfernen | `content/sponsor/KURZNAME.md`, Logo: `make logo KURZ=… LOGO=…` | [Sponsor ändern](AUFGABEN.md#sponsor-ändern-oder-entfernen) |
| den Standplan der Firmenausstellung einbinden | `content/sponsor/_index.md`, Bild in `static/img/` | [Standplan](AUFGABEN.md#standplan-einbinden) |
| Vorträge von Sponsoren zuordnen | `make fahrplan` | [Sponsorenvorträge](AUFGABEN.md#vorträge-von-sponsoren-zuordnen) |
| das Open-Source-Engagement eines Sponsors zeigen | `make dienstleister` | [Open Source](AUFGABEN.md#open-source-engagement-eines-sponsors-zeigen) |
| Datum, Ort, Preise, Stunden für das Helferticket und die festen Links (Ticketshop, pretalx, Videos, Helfersystem, Helferchat, Matrix-Raum …) ändern; andere Links stehen im Text der Seite | `data/konferenz.yaml` | [Eckdaten](AUFGABEN.md#eckdaten-und-werte-im-text) |
| ein Format des Call for Participation (Dauer, Ticket, Beschreibung) | `data/formate.yaml` | [CfP und pretalx](AUFGABEN.md#call-for-participation-und-pretalx-abgleichen) |
| den CfP-Text in pretalx auf den Stand der Website bringen | `make pretalx-text` | [CfP und pretalx](AUFGABEN.md#call-for-participation-und-pretalx-abgleichen) |
| einen Text, der auf mehreren Seiten steht (z. B. Gutscheincode für Beitragende) | `content/bausteine/` | [Werte im Text](REFERENZ.md#werte-im-text) |
| eine E-Mail-Adresse ändern oder im Text verlinken | `data/konferenz.yaml` `kontakt:`, im Text `{{< mail an="orga" >}}` | [Werte im Text](REFERENZ.md#werte-im-text) |
| die Datenschutzerklärung oder die AGB ändern | `content/datenschutz.md`, `content/agb.md`; nur mit Text, den der Vorstand freigegeben hat (offene Punkte in `OFFENE-FRAGEN.md`) | [Text](AUFGABEN.md#text-ändern-verlinken-bild-einfügen) |
| eine Seite oder einen Bereich verbergen, freischalten oder vorab ansehen | Seitenkopf bzw. `_index.md` | [Freischalten](AUFGABEN.md#seite-oder-bereich-verbergen-oder-freischalten) |
| einen aufklappbaren Eintrag (z. B. auf Helfen) | `content/SEITE.md` | [Aufklappbare Einträge](AUFGABEN.md#aufklappbare-einträge) |
| Hotels, Anreise, WLAN, Adresse oder Karte | `content/standort.md`, Adresse in `data/konferenz.yaml` | [Standort](AUFGABEN.md#standort-anreise-hotels-und-karte) |
| einen Termin im Rahmenprogramm oder eine Exkursion | `data/rahmenprogramm.yaml` | [Rahmenprogramm](AUFGABEN.md#rahmenprogramm-und-exkursionen) |
| eine Person ins Team aufnehmen, mit Foto | `make team NAME=… ROLLE=… FOTO=…` (Foto tauschen: ohne `ROLLE`), sonst `data/team.yaml` | [Team](AUFGABEN.md#team) |
| einen Hinweis in der Seitenleiste zeigen oder ausblenden | `data/hinweise.yaml` | [Hinweise](AUFGABEN.md#hinweis-in-der-seitenleiste) |
| die Jobbörse auf der Startseite zeigen | `content/jobboerse.md` | [Jobbörse](AUFGABEN.md#jobbörse-zeigen) |
| Ticketverkauf starten, „vor Ort ausgebucht“ melden | `data/konferenz.yaml` | [Tickets](AUFGABEN.md#ticketverkauf-und-anmeldeseite) |
| eine neue Seite oder einen Menüpunkt | `content/`, `data/konferenz.yaml` `menue:` | [Neue Seite](AUFGABEN.md#neue-seite) |
| nach der Konferenz Videos, Tagungsband, Umfrage und nächste Konferenz zeigen | `data/konferenz.yaml`, `links:`, `videos_online`, `naechste_konferenz` | [Nach der Konferenz](AUFGABEN.md#nach-der-konferenz) |
| das Aussehen oder ein Werkzeug ändern | `assets/css/site.css`, `layouts/`, `werkzeug/` | [CONTRIBUTING.md](../CONTRIBUTING.md) |

Die Dateien in `data/` und die Sponsorenvorlage erklären jedes Feld in Kommentaren.

**Drei Regeln für Dateien in `data/` und den Seitenkopf** (YAML): Einrückung nur mit Leerzeichen, nie mit Tab. Listeneinträge beginnen mit `- `. Text mit Doppelpunkt oder `#` in Anführungszeichen setzen: `titel: "Workshop: Karten"`.

## Wenn etwas nicht klappt

**`make pruefen` meldet etwas.** Jede Meldung nennt, wo der Fehler steckt, zum Beispiel:

```
FEHLER   link          /2027/faq/: Ziel fehlt: /2027/anmeldng/
```

Auf der FAQ-Seite steht ein Link auf `/anmeldng/`, die Seite gibt es nicht: Tippfehler korrigieren. `FEHLER` muss behoben werden, sonst wird der Pull Request nicht gemergt. `WARNUNG` sollte behoben werden. `HINWEIS` dient zur Kontrolle (z. B. offene Entwürfe). Ist die Prüfung im Pull Request rot: auf „Details“ klicken, dort steht dieselbe Liste.

| Problem | Lösung |
|---|---|
| `make vorschau` meldet eine falsche Hugo-Version | `make hugo-installieren`, dann `hash -r` oder neues Terminal |
| `make vorschau`: Port 1313 belegt | Es läuft schon eine Vorschau; dort mit Strg+C beenden |
| Meldung zu YAML oder „mapping values“ | Einrückung oder Doppelpunkt prüfen (die drei Regeln unter [Was ändere ich wo?](#was-ändere-ich-wo)) |
| `git push` wird abgewiesen | Bei GitHub angemeldet? Schreibrechte? Sonst Fork nutzen |
| `git pull` meldet einen Konflikt | Im Pull Request oder beim Orgateam nachfragen, nichts löschen |

## Glossar

| Begriff | Bedeutung |
|---|---|
| Branch | eigener Arbeitsstand neben `main`; eine Änderung entsteht immer in einem Branch |
| Pull Request | Vorschlag, einen Branch in `main` zu übernehmen; dort laufen Prüfung und Vorschau |
| Merge | Übernehmen eines Pull Requests in `main`; danach zeigt die Beta-Vorschau die Änderung |
| Fork | eigene Kopie des Repositorys auf GitHub, für alle ohne Schreibrechte |
| Veröffentlichen | Website bauen und auf den Server laden; erst dann ist eine Änderung live |
| Freischalten | Seite oder Bereich sichtbar machen (Zeile `draft: true` löschen); vorher ansehen mit `make vorschau-entwuerfe` |
| Seitenkopf | Block zwischen den beiden `---` am Anfang einer Markdown-Datei |
| Markdown | einfache Textauszeichnung, z. B. `**fett**` |
| YAML | Format der Dateien in `data/` und des Seitenkopfs: `name: wert` |
| Baustein | `{{% … %}}` oder `{{< … >}}` im Text, z. B. für Datum, Fristen, aufklappbare Einträge |
| Beta-Vorschau | Stand von `main` auf GitHub Pages, mit Leiste „Beta-Entwicklung“ |
