# Prüfung der Doku: LIESMICH, REFERENZ, Betrieb

- **Datum:** 2026-12-19
- **Geprüft:** `2027/LIESMICH.md` (245 Zeilen, rund 1760 Wörter), `2027/REFERENZ.md` (119 Zeilen, rund 1330 Wörter), `doku/betrieb.md` (85 Zeilen, rund 790 Wörter)
- **Maßstab:** Diátaxis; Minimalismus und ISO/IEC/IEEE 26514 bzw. IEC/IEEE 82079-1, soweit übertragbar; Vorlagen von The Good Docs Project und GitHub-Konventionen (README, CONTRIBUTING); ISO 24495-1 und gängige Style Guides
- **Stichproben gegen den Code:** `Makefile`, `werkzeug/pruefen.py`, `werkzeug/bild.py`, `werkzeug/fahrplan.py`, `werkzeug/php-uebertragen.py`, `data/*.yaml`, `archetypes/sponsor.md`, `layouts/shortcodes/`, `hugo.toml`, `.github/workflows/`

## Kurzfazit

Die Aufteilung in drei Dateien nach Zielgruppe ist gelungen. Die LIESMICH ist aufgabenorientiert, kurz und gut auffindbar; alle 17 Sprunglinks stimmen, die meisten Befehle und Namen passen zum Code. Die größten Lücken liegen beim Einstieg für Menschen ohne Git-Erfahrung: GitHub-Anmeldung, `make vorschau` blockiert das Terminal, YAML-Grundregeln, Begriffe wie „Seitenkopf“ und eine Ansprechstelle fehlen. In der Betriebsdoku ist das Veröffentlichen zu ungenau: Es fehlt, von welchem Stand gebaut wird, und `public/` wird entgegen dem Text nicht geleert. Einige Beispiele weichen von den echten Namen ab (`programm`, Menüeintrag ohne `text`).

## Einordnung je Datei

| Datei | Diátaxis-Art | Zielgruppe genannt | Bewertung |
|---|---|---|---|
| `2027/LIESMICH.md` | How-to (Anleitung), mit Tutorial-Anteil („So läuft eine Änderung“, „Einmal einrichten“) und einer Aufgaben-Übersicht | ja (Z. 3) | gut; Einstieg für Neue noch lückenhaft, einzelne Beispiele falsch |
| `2027/REFERENZ.md` | Referenz, mit etwas How-to (Z. 42, 74–79, 99) und Regeln für Entwickler (Z. 113–119) | indirekt (Z. 3) | gut; wenige Ungenauigkeiten, zwei Abschnitte am falschen Ort |
| `doku/betrieb.md` | How-to für Admins, mit Erklärungsanteilen (Z. 13, 33) | ja (Z. 3) | brauchbar; Veröffentlichen zu knapp und sachlich ungenau |
| fehlt | **Erklärung** für das Orgateam (wie hängen Inhalt, Daten, Vorschau, Merge und Veröffentlichung zusammen) und ein **Tutorial** „Erste Änderung“ | – | ADRs erklären für Entwickler, nicht für die Orga |

## Befunde nach Priorität

### Hoch

1. **`make vorschau` blockiert das Terminal** (LIESMICH Z. 20–24). Der Block liest sich wie eine Folge von Befehlen, die man nacheinander eintippt. `make vorschau` läuft aber, bis man es mit Strg+C beendet; `make pruefen` und `git` brauchen ein zweites Terminal. **Vorschlag:** Kommentar ergänzen: „läuft weiter; die folgenden Befehle in einem zweiten Terminal, beenden mit Strg+C“.
2. **GitHub-Anmeldung und Git-Identität fehlen** (LIESMICH Z. 34–44). Ohne `git config user.name/user.email` und ohne Anmeldung (SSH-Schlüssel oder Token bzw. `gh auth login`) scheitert `git push` (Z. 24). Für die Zielgruppe „ohne Vorwissen zu Git“ ist das die häufigste Hürde. **Vorschlag:** zwei Zeilen in „Einmal einrichten“ plus Verweis auf die GitHub-Hilfe zur Anmeldung; dazu der Satz, dass man ein GitHub-Konto und Schreibrechte (oder einen Fork) braucht.
3. **`~/.local/bin` ist oft nicht im `PATH`** (LIESMICH Z. 42, betrieb Z. 38–39). `make hugo-installieren` legt Hugo dort ab. Unter Ubuntu und Debian kommt der Ordner erst nach einer neuen Anmeldung in den `PATH`, wenn er vorher nicht existierte; `hash -r` hilft dann nicht. Außerdem braucht das Ziel `curl`, das in der `apt`-Zeile (Z. 41) fehlt. **Vorschlag:** `curl` in die `apt`-Zeile; Hinweis „Findet `make hugo-version` Hugo nicht: einmal ab- und wieder anmelden“.
4. **Veröffentlichen baut womöglich den falschen Stand** (betrieb Z. 5–11). Es fehlt, dass vor `make bauen` der aktuelle `main` geholt werden muss (`git switch main && git pull`) und `make pruefen` ohne Fehler laufen soll. Sonst landet ein ungemergter Branch auf dem Server. **Vorschlag:** drei nummerierte Schritte: `main` holen, `make pruefen`, `make bauen`, dann hochladen.
5. **„`public/` entsteht bei jedem Bau neu“ stimmt nicht** (betrieb Z. 11). `make bauen` ruft `hugo --minify --noBuildLock` auf (`Makefile` Z. 36–37); Hugo löscht alte Dateien in `public/` nicht. Eine Seite, die wieder auf `draft: true` gesetzt wurde, bleibt als HTML liegen und wird mit hochgeladen. Der Satz „Entwürfe kommen nie mit“ ist dann falsch. **Vorschlag:** im Makefile `--cleanDestinationDir` ergänzen (oder `public/` vorher löschen) und die Doku daran anpassen; das ist eine Code-Änderung, hier nur gemeldet.
6. **Hochladen ist nicht beschrieben** (betrieb Z. 11). „Seinen Inhalt auf den Server legen, so wie heute der Ordner `2027/` dort liegt“ setzt Wissen voraus, das neue Admins nicht haben: Zugang, Werkzeug (z. B. `rsync`), Zielpfad, Kontrolle danach, Rückweg bei Fehlern. **Vorschlag:** ein Befehlsbeispiel mit Platzhaltern (`rsync -av --delete public/ <benutzer>@<server>:<pfad>/2027/`), wer Zugang vergibt, und wie man auf den vorigen Stand zurückgeht.
7. **Beispiel-Frist `programm` gibt es nicht** (LIESMICH Z. 105, 108). In `data/konferenz.yaml` heißt sie `programm_veroeffentlichung` (Z. 41). Wer `{{% frist "programm" "am" %}}` kopiert, bekommt einen Fehler. **Vorschlag:** echten Namen verwenden.

### Mittel

8. **„Seitenkopf“ wird nicht erklärt** (LIESMICH Z. 127, 133, 151, 219; REFERENZ Z. 58). Gemeint ist der Block zwischen den beiden `---` am Dateianfang (Front Matter). **Vorschlag:** beim ersten Vorkommen ein Halbsatz, oder ein kleines Glossar (siehe „Fehlende Inhalte“).
9. **YAML-Grundregeln fehlen** (LIESMICH, alle Aufgaben mit `data/`). Einrückung mit Leerzeichen, Anführungszeichen bei Doppelpunkt, `- ` für Listeneinträge: Das sind die häufigsten Fehler von Neuen. `make pruefen` meldet sie, aber die Anleitung bereitet nicht darauf vor. **Vorschlag:** drei Regeln als kurzer Kasten vor „Aufgaben“ oder in „Wenn `make pruefen` meckert“.
10. **Menüeintrag unvollständig** (LIESMICH Z. 219). „eine Zeile mit `seite: <name>` ergänzen“: Jeder Eintrag unter `menue:` hat zwei Zeilen, `seite` und `text` (`data/konferenz.yaml` Z. 168–184). **Vorschlag:** Zweizeiler als Beispiel.
11. **Wo liegt welche Seite?** (LIESMICH Z. 52). `content/<seite>.md` stimmt nicht für Bereiche: Anmeldung, Programm, Rahmenprogramm und Sponsoren liegen in `content/<bereich>/_index.md`, die Startseite in `content/_index.md`. **Vorschlag:** in der Tabelle „`content/<seite>.md` oder `content/<bereich>/_index.md`“, dazu ein Satz zur Startseite.
12. **Vorschau bei Forks** (LIESMICH Z. 13, 27). Z. 13 verspricht den Vorschau-Link nach 2–3 Minuten. Bei Pull Requests von Nicht-Mitgliedern kommt er erst, wenn ein Mitglied das Label `vorschau` setzt (`website-vorschau.yml` Z. 64–69; betrieb Z. 51). **Vorschlag:** Z. 27 ergänzen: „Die Vorschau erscheint dann erst, wenn jemand aus dem Team sie freigibt.“
13. **macOS und Windows nur angedeutet** (LIESMICH Z. 36). „Dieselben Programme installieren“ reicht nicht: `make hugo-installieren` lädt nur Linux x86-64 (`Makefile` Z. 47–55), Windows hat kein `make`, die Python-Pakete heißen dort anders (`pyyaml`, `pillow`). Unter Ubuntu heißt das Chromium-Paket `chromium-browser` (Snap), `chromium` gibt es nur unter Debian. **Vorschlag:** ehrlich sagen „Getestet unter Linux; unter Windows WSL nutzen; macOS: Hugo in der Version aus `.hugo-version` von der Release-Seite“, und den Paketnamen für Ubuntu nennen.
14. **Doppelungen zwischen den Dateien** (widerspricht ADR 0033, „jede Angabe in genau einer Datei“):
    - Preise in Anführungszeichen: LIESMICH Z. 202 und REFERENZ Z. 48.
    - `title`/`description`/`nav` und 40–160 Zeichen: LIESMICH Z. 219 und REFERENZ Z. 60–62.
    - Überschriftenebenen `###`/`####`: LIESMICH Z. 80 und REFERENZ Z. 63.
    - Leere Felder stehen lassen: LIESMICH Z. 123 und REFERENZ Z. 71.
    - Hugo installieren: LIESMICH Z. 42 und betrieb Z. 37–41.
    - Keine Zeitsteuerung: LIESMICH Z. 32 und betrieb Z. 13.

    **Vorschlag:** In der LIESMICH stehen lassen, was man für die Aufgabe braucht (das ist bei kurzen Regeln vertretbar), in der REFERENZ dann streichen oder nur verweisen. Mindestens die 40–160 Zeichen und die Überschriftenregel nur einmal.
15. **Medienpartner, Veranstalter, Kooperationspartner aufnehmen** hat kein Rezept (LIESMICH Z. 123 verweist nur; REFERENZ Z. 74–79). Die REFERENZ sagt „nur `title`, `stufe`, `logo`, `weight`, `website`“ plus `build: render: never`. `make sponsor` legt aber alle Felder an, und die LIESMICH sagt „keine neuen Zeilen schreiben“ (Z. 123). Das widerspricht sich für diesen Fall. **Vorschlag:** kurzes Rezept in der LIESMICH: `make sponsor NAME=…`, `stufe` setzen, die drei Zeilen `build:` … ergänzen, übrige Felder leer lassen.
16. **Neue Vorträge von Hand ergänzen** (LIESMICH Z. 140). In der Vorlage steht `vortraege: []` (`archetypes/sponsor.md`). Wer dort `- code: ABCDEF` darunterschreibt, ohne `[]` zu entfernen, erzeugt ungültiges YAML. **Vorschlag:** dreizeiliges Beispiel mit `vortraege:`, `- code: ABCDEF`, `  aktiv: true`.
17. **Beispielmeldung passt nicht zum Text** (LIESMICH Z. 235–239). „Jede Meldung nennt Datei, Zeile und was zu tun ist“; das Beispiel nennt eine Adresse, keine Zeile und keine Handlung. **Vorschlag:** Satz abschwächen („nennt, wo der Fehler steckt“) und das Beispiel in einem Satz übersetzen: „Auf der FAQ-Seite steht ein Link auf `/anmeldng/`, die Seite gibt es nicht; Tippfehler korrigieren.“
18. **Rot heißt nicht automatisch gesperrt** (LIESMICH Z. 241). Der Merge ist nur blockiert, wenn der Branch-Schutz eingerichtet ist (betrieb Z. 60–66, laut Projektstand noch offen). **Vorschlag:** „…und der Pull Request soll nicht gemergt werden“.
19. **Neuer Jahrgang unvollständig** (betrieb Z. 17–29). Es fehlen: `.hugo-version` prüfen (ADR 0011: Version zu Beginn eines Jahrgangs), `data/fahrplan.json` und `vortraege:` leeren, `data/hinweise.yaml` durchsehen, `404`-Eintrag im Webserver für das neue Jahr (Z. 15), und die Jahreszahl in LIESMICH und REFERENZ (17 Stellen mit „2027“, z. B. Z. 20, 40) sowie in betrieb Z. 3. **Vorschlag:** Schritte ergänzen; in der Doku möglichst „`<jahr>`“ oder „der neueste Jahrgangsordner“ schreiben.
20. **Verweise sind nicht klickbar** (LIESMICH Z. 5–7, 36, 67, 114, 145, 203, 227; REFERENZ Z. 3; betrieb Z. 3). Dateinamen stehen als Code, nicht als Link. Auf GitHub muss man sie selbst suchen; `doku/betrieb.md` liegt von `2027/` aus unter `../doku/betrieb.md`. **Vorschlag:** relative Markdown-Links, z. B. `[Referenz](REFERENZ.md#fristen-im-text)`, `[Betrieb](../doku/betrieb.md#veröffentlichen)`.

### Niedrig

21. **Platzhalter mit spitzen Klammern** (LIESMICH Z. 39–40, 55; betrieb Z. 58, 72, 80). Kopiert man `<organisation>` in die Shell, deutet sie `<` als Umleitung. **Vorschlag:** beim Klonen die echte Adresse des Repositorys nennen, sobald sie feststeht; sonst einheitlich `BEISPIEL` in Großbuchstaben oder einen Satz „Spitze Klammern ersetzen“.
22. **Begriff „Platzhalter“ doppelt belegt** (LIESMICH Z. 5, 145; REFERENZ Z. 3). Gemeint sind einmal `{{% wert %}}`, einmal `<name>` in Beispielen und in der Personendaten-Regel „Vorname Nachname“ (REFERENZ Z. 119). **Vorschlag:** für `{{% … %}}` durchgehend „Baustein“ oder „Shortcode“ sagen.
23. **„Bild aufnehmen“ ist doppeldeutig** (LIESMICH Z. 79, 118, 192, 221). Man denkt an Fotografieren. **Vorschlag:** „Bild hinzufügen“ oder „Bild vorbereiten“.
24. **Drei Begriffe für Ähnliches:** „freischalten“, „veröffentlichen“, „live“, „mergen“ (LIESMICH Z. 13, 29–32, 147–162). Der Unterschied ist zentral (Merge ≠ live). **Vorschlag:** im Glossar je ein Satz; in Z. 32 schon gut erklärt, Überschrift Z. 147 könnte „Seite verbergen oder freischalten“ heißen.
25. **Bildgrenze ungenau** (REFERENZ Z. 93–97). „höchstens 300 KB“: `bild.py` warnt ab 300 KB, Fehler erst ab 1000 KB (`KB_ZIEL`, `KB_GRENZE`). **Vorschlag:** „Ziel 300 KB (Warnung), über 1000 KB Fehler“.
26. **`ende_wochentag` und `ende_kurz` in einer Zeile** (REFERENZ Z. 15) mit einem Ergebnis „Samstag, 13.03.“. Unklar, was welcher Wert liefert. **Vorschlag:** zwei Zeilen.
27. **Regel für neue Fristnamen passt nicht zu den vorhandenen** (LIESMICH Z. 112). „beginnend mit dem Thema“: Vorhanden sind auch `cfp_ende`, `voting_start`, `stand_anmeldung`, `infos_teilnehmende`. **Vorschlag:** „kurz, klein, mit `_`; ähnlich wie die Namen daneben“.
28. **Workflow-Auslöser** (betrieb Z. 47). „bei jedem Pull Request und Push“: Push nur auf `main` (`website-hugo.yml` Z. 12–13). Kleinigkeit.
29. **Personendaten-Regel und Gestaltung in der REFERENZ** (REFERENZ Z. 113–119). Beides richtet sich an Entwickler, nicht an die Inhaltspflege. **Vorschlag:** in eine `CONTRIBUTING.md` bzw. Entwicklerdoku verschieben; in der REFERENZ ein Satz mit Verweis.
30. **Begründungen in Betrieb** (betrieb Z. 13 „Weil die Phase im Browser umschaltet …“, Z. 33 „Hugo hat keine Langzeitversion“). Gehört in ADR 0006 bzw. 0011; hier reicht die Handlung.
31. **Jobbörse fehlt** in allen drei Dateien. `content/jobboerse.md` erklärt sich zwar im Kommentar, aber niemand findet die Datei über „Was ändere ich wo?“. **Vorschlag:** eine Tabellenzeile.
32. **Webeditor-Weg nur als Satz** (LIESMICH Z. 15). Das ist gewollt kurz. Ein Halbsatz mit dem Weg („Datei auf GitHub öffnen, Stift-Symbol, ‚Create a new branch and start a pull request‘“) würde Neuen ohne Installation trotzdem den Start ermöglichen.
33. **Widerspruch im Code, nicht in der Doku:** `werkzeug/pruefen.py` Z. 7 nennt `--streng` „für GitHub vor dem Mergen“, der Workflow ruft es ohne `--streng` auf (`website-hugo.yml` Z. 49). Die LIESMICH (Z. 242, „WARNUNG sollte behoben werden“) passt zum Workflow; der Kommentar im Skript sollte angepasst werden.

## Fehlende Inhalte

- **Hilfe und Ansprechstelle** (LIESMICH): nur „im Pull Request nachfragen“ (Z. 245). Es fehlt, an wen man sich ohne Pull Request wendet (Orga-Mailadresse steht schon als `links.mail` in `konferenz.yaml`, ein Chat-Kanal?) und wer Schreibrechte vergibt.
- **Rollen:** wer mergt, wer veröffentlicht, wer Admin ist (nur als Funktion, ohne Namen).
- **Kleines Glossar** (LIESMICH, 6–8 Begriffe): Pull Request, Branch, Merge, Fork, Seitenkopf, Markdown, YAML, Shortcode bzw. Baustein, Beta-Vorschau.
- **Kurze Erklärung „So ist die Website aufgebaut“** (LIESMICH, 4–5 Sätze): `content/` = Texte, `data/` = Eckdaten, Hugo baut daraus HTML, Phasen schalten im Browser um, Merge ≠ live.
- **Fehlerbehebung jenseits von `make pruefen`:** Hugo-Version falsch, Port 1313 belegt, `git push` abgewiesen, Branch veraltet (`git pull` bzw. Konflikt), YAML-Einrückungsfehler.
- **README im Wurzelverzeichnis:** Es gibt keine. Auf der GitHub-Startseite sieht man nur Ordner. Zwei, drei Sätze mit Link auf die LIESMICH des neuesten Jahrgangs und auf `doku/betrieb.md` würden reichen.
- **Betrieb:** Hochladen mit Beispielbefehl, Rückweg bei Fehlern, Kontrolle nach dem Veröffentlichen, Zugangsverwaltung im Repository.
- **Lizenz** der Inhalte und des Codes (GitHub-Konvention), sofern gewünscht.

## Was gut ist und bleiben soll

- **Klare Aufteilung nach Zielgruppe** und Verweise oben in jeder Datei (LIESMICH Z. 5–7, REFERENZ Z. 3, betrieb Z. 3).
- **Die Tabelle „Was ändere ich wo?“** (LIESMICH Z. 48–69): Aufgabe → Datei → Rezept. So findet man eine typische Aufgabe in unter einer Minute. Alle 17 Sprunglinks funktionieren.
- **Kurze Rezepte mit einer Handlung je Punkt** und Beispielen, die zum Code passen: `make sponsor`, `bild.py --nach`, `{{< frage >}}`, `{{< entwurf >}}`, `cascade: draft`, `?phase=shop`, die Fundzeile von `make pruefen` im echten Format.
- **„Wann ist die Änderung live?“** (LIESMICH Z. 29–32) trennt Beta-Vorschau und echte Website. Das ist für die Zielgruppe zentral.
- **Bedeutung von FEHLER, WARNUNG, HINWEIS** (LIESMICH Z. 241–243) knapp und handlungsleitend.
- **Fristen-Tabelle** (REFERENZ Z. 26–31) zeigt Ergebnis mit und ohne Tag; das macht den Baustein verständlich.
- **Verweis auf die Kommentare in den Dateien** statt doppelter Feldlisten (LIESMICH Z. 69, REFERENZ Z. 68): hält die Doku kurz und aktuell.
- **Betrieb:** Fork-Test und Branch-Schutz als nummerierte Schritte mit den echten Namen der Workflows und Einstellungen.
- **Länge:** rund 3900 Wörter für alle drei Dateien statt 4750 für eine. Die LIESMICH ist mit gut 1700 Wörtern für eine Anleitung angemessen.

## Abgleich mit dem früheren Review

Die meisten Punkte aus `2026-12-19-liesmich-review.md` sind erledigt: Einrichten, Ablauf mit Git, Links und Bilder, Sponsor ändern, Meldungen von `make pruefen`, alter Branchname, `cp -r` ohne `public/`, Admin-Themen ausgelagert. Offen oder nur teilweise erledigt: macOS, Windows und ARM (dort Nr. 22, hier Nr. 13), Webeditor-Weg (dort Nr. 2, hier Nr. 32, bewusst gekürzt), Medienpartner aufnehmen (dort Nr. 16, hier Nr. 15), Jobbörse (dort Use-Case 20, hier Nr. 31).
