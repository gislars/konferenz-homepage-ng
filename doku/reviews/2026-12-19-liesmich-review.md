# Review der Anleitung `2027/LIESMICH.md`

Stand: 2026-12-19. Geprüft wurde die Fassung mit 454 Zeilen (ca. 4750 Wörter). Zeilennummern beziehen sich auf diese Fassung. Stichproben gegen `Makefile`, `werkzeug/`, `data/`, `archetypes/`, `layouts/shortcodes/`, `assets/css/site.css` und `.github/workflows/`.

Zielgruppe: Menschen aus dem Orgateam, die Inhalte ändern oder ergänzen wollen, oft ohne Vorwissen zu Hugo oder Git.

## Kurzfazit

Die Anleitung ist inhaltlich sorgfältig und fast überall korrekt; die Stichproben haben nur wenige echte Fehler gefunden. Ihr Problem ist die Mischung: Orga-Rezepte, Regelwerk, Gestaltungsregeln, Admin-Einrichtung und Übergangsthemen stehen gleichrangig in einem Dokument. Der Arbeitsablauf steht zwar früh (Z. 9–19), setzt aber Git, Branches und eine lokale Installation stillschweigend voraus und vermischt sich sofort mit der Technik der Vorschau. Die Tabelle „Was ändere ich wo?“ (Z. 60–82) ist das stärkste Element und sollte zum Rückgrat werden. Empfehlung: aufteilen in eine kurze Orga-Anleitung (Schnellstart plus Aufgaben-Rezepte, ca. 1500–2000 Wörter) und daneben eine Referenz sowie eine Admin-Seite.

## Befunde nach Priorität

### Hoch: verhindert, dass Neue loslegen

1. **Der Einstieg fehlt.** Es gibt keinen Abschnitt „Einmalig einrichten“: Repository holen (`git clone`), Hugo installieren, Python-Pakete installieren. Die Voraussetzungen stehen versteckt am Ende des Prüfen-Abschnitts (Z. 56), die Hugo-Installation erst in Z. 393–405. Wer die Anleitung von oben liest, scheitert an Schritt 1 (Z. 11).
2. **Der Ablauf einer Änderung ist zu knapp für Git-Neulinge.** Z. 11 sagt nur „Branch anlegen, ändern, `make pruefen`“. Es fehlen: aktuellen Stand holen, committen, pushen, Pull Request öffnen (wohin, gegen welchen Branch), wer prüft und mergt. Es fehlt auch der einfache Weg für kleine Textänderungen direkt im GitHub-Webeditor (Datei öffnen, Stift, „Propose changes“): Die Vorschau im Pull Request (Z. 12) macht genau diesen Weg ohne lokale Installation möglich, er wird aber nicht genannt.
3. **Veröffentlichen ist nicht als Teil des Ablaufs erklärt.** Z. 13 endet mit „wird gemergt“; die eigentliche Veröffentlichung (Z. 406–416) steht 400 Zeilen später und sagt nicht, wer `public/` wie auf den Server bringt und wer dafür Zugang hat. Für die Zielgruppe ist unklar, ob ihre Änderung nach dem Merge live ist oder nicht. Der Unterschied „Beta-Vorschau nach Merge“ (Z. 17) gegen „echte Website nach `make bauen` und Hochladen“ muss im Ablauf selbst stehen.
4. **Wie man mit Fehlermeldungen umgeht, fehlt.** Z. 56 erklärt nur die drei Stufen `FEHLER`/`WARNUNG`/`HINWEIS`. Ein Beispiel einer Meldung und „was tun, wenn die Prüfung auf GitHub rot ist“ würden mehr helfen als die Liste aller Prüfregeln (Z. 43–52).
5. **Interne Links werden nirgends erklärt.** Wie man auf eine andere Seite der Website verlinkt, ist eine der häufigsten Aufgaben. Die Inhalte nutzen `[Text](/helfen/)` ohne Jahrgang und `/sponsoren/` statt des Ordnernamens `content/sponsor/` (`content/sponsor/_index.md` setzt `url: /sponsoren/`). Beides ist für Neue nicht erratbar. Ebenso fehlt, wie man ein Bild in einen Text einbaut.

### Mittel: Gliederung, Doppelungen, Fremdkörper

6. **Fremdkörper am Anfang:** Die Regel „keine persönlichen Daten in Doku und Code“ (Z. 21–27) steht vor allen Arbeitsschritten. Für Inhaltspflege ist sie kaum relevant (dort dürfen Namen stehen); sie gehört in die Referenz bzw. ist schon ADR 0010.
7. **Phasen im Vorschau-Abschnitt:** Die vier Phasen und `?phase=` (Z. 35) sind Wissen zur Anmeldeseite und stehen dort ein zweites Mal (Z. 217). Einmal erklären, an einer Stelle.
8. **Falsch eingeordneter Block:** „Worauf man in `data/konferenz.yaml` achten muss“ (Z. 220–228) steht unter „Anmeldeseite ändern“, betrifft aber Links, Markdown und `woche` in der ganzen Datei. Davor eine doppelte Leerzeile (Z. 218–219), danach fehlt die Leerzeile vor „### Neuer Sponsor“ (Z. 228/229). Ebenso fehlt eine Leerzeile vor „## Veröffentlichen“ (Z. 405/406).
9. **Überschriftenebenen uneinheitlich:** Die Rezepte stehen als `###` unter „Was ändere ich wo?“, aber „Bilder“, „Neues Jahr“, „Veröffentlichen“ sind `##` auf gleicher Ebene wie Admin-Themen („Vorschau einrichten“, „Hugo-Version“). Aufgaben und Hintergrund sind dadurch nicht unterscheidbar.
10. **Sponsoren-Teil zu lang (Z. 229–336, über 100 Zeilen).** Er mischt das Rezept „Sponsor anlegen“ mit Darstellungsbeschreibung (Z. 291, Z. 293), Bausteinen der Sponsorenseite (Z. 295–301) und Regeln für leere Felder (Z. 237), die so auch schon im Archetyp `archetypes/sponsor.md` als Kommentar stehen. Das vollständige Beispiel (Z. 255–284) wiederholt den Archetyp fast Zeile für Zeile.
11. **Innerer Widerspruch im Sponsoren-Teil:** „Zwei Bausteine“ (Z. 295), aufgezählt werden drei (Z. 297–299). Der Satz „Laut Broschüre gibt es einen Stand nur ab Silber …“ (Z. 298) steht beim Baustein `stellen`, gehört aber zu `ausstellung`.
12. **Zu technisch für die Zielgruppe:** Beta-Leiste mit Partial-Pfad und `HUGO_ENVIRONMENT` (Z. 17), Liste aller Prüfregeln (Z. 45–52), Hinweis auf Schema und Editor-Erweiterung (Z. 54; nützlich, aber als Tipp in die Referenz), `bildmasse.html` (Z. 366), Workflow-Dateinamen (Z. 58, Z. 426), Hugo-Fehlermeldung bei direktem Aufruf (Z. 405).
13. **„Einheitliches Schriftbild“ (Z. 338–354) ist Gestaltungsregel, keine Orga-Aufgabe.** Die Orga braucht nur Z. 353 („im Text nur fett und kursiv, keine eigenen Farben oder Größen“). Der Rest gehört in die Entwickler-Doku bzw. ADR 0032.
14. **„Vorschau einrichten“, Fork-Test und Branch-Schutz (Z. 424–454)** sind einmalige Admin-Aufgaben und machen ein Siebtel des Dokuments aus.
15. **Übergangsthema PHP (Z. 418–422)** betrifft nur eine Person und nur bis zum Livegang; es sollte nicht in der Orga-Anleitung stehen.

### Mittel: sachlich falsch oder veraltet

16. **Fork-Test nennt den alten Branch `hugo-umstellung`** (Z. 438, 439, 441). Der Hauptbranch heißt inzwischen `main`; der Text ist ein Überbleibsel.
17. **PHP-Übertragung missverständlich:** Z. 420 spricht von „PHP-Dateien in `2027/`“. In diesem Repository ist `2027/` aber der Hugo-Ordner; die PHP-Dateien liegen im alten Repository. Der Aufruf (Pfad zum alten Repository, Ref, Zielordner, laut Kopf von `werkzeug/php-uebertragen.py`) fehlt.
18. **Schriftskala unvollständig:** Die Tabelle (Z. 342–350) nennt nur die Desktop-Werte. Auf dem Handy gelten für `--text-xl/xxl/xxxl` 19/21/23 px (`site.css` Z. 307, ADR 0032).
19. **Medienpartner (Z. 79):** „für die bisherigen Partner liegen Dateien bereit … dort die Zeile `draft: true` löschen“. Nur zwei der fünf genannten Dateien enthalten `draft: true`; die übrigen sind schon freigeschaltet.
20. **Regelverstoß gegen die eigene Regel (Z. 23):** Z. 79 nennt fünf Partner mit ihren Dateinamen, Z. 293 nennt Veranstalterorganisationen. Das widerspricht „keine echten Namen … in `LIESMICH.md`“. Besser: „siehe `content/sponsor/`“.
21. **Neues Jahr, Schritt 1 (Z. 383):** `cp -r 2027 2028` kopiert `public/` und `resources/` mit; „(ohne `public/` und `resources/`)“ sagt nicht, wie. Besser ein Befehl, der sie ausschließt, oder „danach löschen“.
22. **`make hugo-installieren` lädt nur die Linux-Fassung (amd64)** (`Makefile`, Ziel `hugo-installieren`). Z. 397–403 sagt nicht, was auf macOS, Windows oder ARM-Rechnern zu tun ist.
23. **Hinweise in der Seitenleiste:** Z. 76 sagt „auf dem Handy nach dem Inhalt“ (entspricht ADR 0029); der Kopfkommentar in `data/hinweise.yaml` sagt noch „auf dem Handy unter dem Menü“. Die Datei sollte angepasst werden, nicht die Anleitung.
24. **„links unter ‚Auf dieser Seite‘“ (Z. 118)** gilt nur auf dem Desktop; auf dem Handy ist die Liste aufklappbar vor dem Inhalt (ADR 0029).

### Niedrig: Stil und Kleinigkeiten

25. Z. 3–7 sind fünf Einzelsätze ohne Leerzeilen; als Einleitung wäre ein Satz „Wofür ist diese Anleitung, wo fange ich an?“ hilfreicher.
26. Der Baustein `{{< entwurf >}}` wird in Z. 96 nur nebenbei genannt; dass `make pruefen` offene Entwürfe auflistet, steht nur im Shortcode. Eine Zeile im Rezept „Text vorbereiten, aber noch nicht zeigen“ reicht.
27. `vor_ort_ausgebucht` (Z. 217) ist ein eigener Anwendungsfall („Vor Ort ausgebucht melden“), steht aber am Ende eines langen Absatzes.
28. Eine Liste aller `make`-Befehle fehlt; Z. 5 verweist nur auf `make`.

### Stichproben, die stimmen

- `make pruefen` dauert wenige Sekunden (gemessen: ca. 3,5 s mit Chromium; Z. 40), ohne Chromium gibt es einen Hinweis (Z. 56; `pruefen.py` Z. 918).
- `{{% wert %}}` bricht bei unbekanntem Namen mit Meldung ab (Z. 154; `layouts/shortcodes/wert.html`).
- `{{% frist %}}` kennt zusätzlich `shop_start`, `konferenz_beginn`, `konferenz_ende`, `storno_ende` (Z. 166, Z. 183; `frist.html`).
- Fristnamen und Themen-Reihenfolge (Z. 181) entsprechen `data/konferenz.yaml` Z. 31–53.
- `make sponsor` und Archetyp (Z. 251) passen; `bild.py --nach` und `--probe` (Z. 250, Z. 377), `pruefen.py --stile` (Z. 354), Regel `vorjahr` (Z. 388), Label `vorschau` (Z. 15), Workflow-Namen (Z. 442, 444), Python 3.11 wegen `tomllib` (Z. 56) stimmen.
- `make pruefen-schnell` ist aus dem `Makefile` entfernt und in der Anleitung nicht mehr erwähnt; das ist konsistent.

## Use-Cases der Zielgruppe

Häufigkeit: **oft** = mehrmals im Monat in der heißen Phase, **gelegentlich** = einige Male pro Jahrgang, **selten** = einmal pro Jahrgang oder seltener. Spalte „heute“: wie gut die Aufgabe in der jetzigen Anleitung auffindbar ist.

| Nr. | Aufgabe | Häufigkeit | heute |
|---|---|---|---|
| 0 | Einmalig einrichten (Repository holen, Hugo, Python-Pakete) | einmal pro Person | fehlt als Abschnitt (Z. 56, 393) |
| 1 | Kleine Textkorrektur auf einer Seite (auch ohne lokale Installation) | oft | Tabelle Z. 67, Ablauf ohne Webeditor-Weg |
| 2 | Änderung ansehen, prüfen, einreichen, veröffentlichen | bei jeder Änderung | verteilt auf Z. 9–19, 37–58, 406–416 |
| 3 | Eckdaten ändern: Datum, Ort, Preise, Links | gelegentlich | gut (Z. 64, 137–154) |
| 4 | Frist eintragen oder ändern, Monat später durch Tag ersetzen | oft | gut (Z. 156–184) |
| 5 | Ticketverkauf starten, Ticketshop-Start vom Monat auf den Tag umstellen | selten, aber kritisch | versteckt (Z. 179) |
| 6 | „Vor Ort ausgebucht“ setzen | selten, aber eilig | versteckt (Z. 217) |
| 7 | Seite oder Bereich freischalten bzw. noch verbergen | gelegentlich | gut (Z. 84–98) |
| 8 | Vorbereiteten Text verbergen (`entwurf`) | gelegentlich | nur Nebensatz (Z. 96) |
| 9 | FAQ-Frage ergänzen oder ändern | oft | gut (Z. 186–198) |
| 10 | Aufklappbaren Eintrag auf anderer Seite (z. B. Helfen) | gelegentlich | gut (Z. 200–213) |
| 11 | Link auf andere Seite oder Abschnitt setzen | oft | fehlt |
| 12 | Bild in einen Text einbauen, Bild aufnehmen | gelegentlich | Aufnehmen ja (Z. 356–377), Einbauen fehlt |
| 13 | Sponsor anlegen (Logo, Datei, Werte) | oft in der Akquise | vorhanden, aber lang (Z. 229–312) |
| 14 | Sponsor ändern: Stufe, Logo tauschen, Stand, Stellen; Sponsor entfernen | oft | Stand/Stellen ja (Z. 314–320), Stufe/Logo/Entfernen fehlen |
| 15 | Sponsorenvorträge zuordnen (`make fahrplan`) | gelegentlich ab Programm | gut (Z. 322–336) |
| 16 | Medienpartner oder Kooperationspartner aufnehmen | gelegentlich | Z. 79, 293, 303–308, verstreut |
| 17 | Termin im Rahmenprogramm oder Exkursion: anlegen, absagen, entfernen | gelegentlich | gut (Z. 120–135) |
| 18 | Person im Team ergänzen (mit Foto) | gelegentlich | nur Tabellenzeile (Z. 80); `data/team.yaml` erklärt sich selbst |
| 19 | Hinweis in der Seitenleiste ein- und ausschalten | gelegentlich | nur Tabellenzeile (Z. 76) |
| 20 | Jobbörse zeigen oder ausblenden | selten | nur Tabellenzeile (Z. 77) |
| 21 | Neue Seite anlegen, ins Menü aufnehmen | selten | gut (Z. 68–69, 100–118) |
| 22 | Seite entfernen | selten | nur Tabellenzeile (Z. 70) |
| 23 | Nach der Konferenz: Videos, Tagungsband, Nachlese | einmal pro Jahrgang | nur Tabellenzeile (Z. 78) |
| 24 | Neuen Jahrgang anlegen | einmal pro Jahr | vorhanden (Z. 379–391), mit Lücke (Befund 21) |
| 25 | Hugo-Version aktualisieren | selten, Admin | vorhanden (Z. 393–405) |
| 26 | Vorschau, Pages und Branch-Schutz einrichten | einmalig, Admin | vorhanden (Z. 424–454) |

Sinnvolle Reihenfolge in der Orga-Anleitung: erst 0–2 (Einstieg und Ablauf), dann nach Häufigkeit 1, 9, 4, 13–15, 11, 3, 7–8, 10, 17–19, 12, 5–6, 21–23. Die Fälle 24–26 gehören in die Admin-Seite.

## Ein Dokument oder mehrere?

### Abwägung

**Ein Dokument** hat den Vorteil, dass man alles mit der Suchfunktion findet und nichts veraltet, weil es nur eine Stelle gibt. Bei knapp 5000 Wörtern, von denen nach Schätzung gut ein Drittel Admin-, Gestaltungs- oder Übergangsthemen sind, verliert die Zielgruppe aber den Überblick. Kürzen allein reicht nicht, weil die Admin-Teile gebraucht werden.

**Mehrere Dokumente** trennen Zielgruppen sauber. Risiko: Verweise brechen, Inhalte doppeln sich wieder. Das lässt sich klein halten, wenn jede Datei eine klar benannte Zielgruppe hat und die Orga-Anleitung nur an wenigen Stellen verweist.

Ein Teil der Länge lässt sich ohne Aufteilung loswerden: Die Kommentare in `data/konferenz.yaml`, `data/team.yaml`, `data/hinweise.yaml`, `data/rahmenprogramm.yaml` und im Archetyp erklären die Felder bereits. Die Anleitung kann dorthin verweisen, statt Felder zu wiederholen. Begründungen stehen in den ADRs.

### Empfehlung

Drei Dateien im Jahrgangsordner bzw. in `doku/`, dazu die vorhandenen ADRs:

**1. `2027/LIESMICH.md`: Anleitung für das Orgateam (Ziel: 1500–2000 Wörter, auf einer Bildschirmseite der Überblick)**

1. Wofür diese Anleitung ist (2–3 Sätze), Verweise auf die anderen Dateien.
2. So läuft eine Änderung (5–7 nummerierte Schritte): holen, ändern, `make vorschau`, `make pruefen`, committen und Pull Request, Vorschau-Link ansehen, Merge; danach veröffentlicht wer was wie. Dazu der kurze Weg über den GitHub-Webeditor für kleine Textänderungen.
3. Einmalig einrichten (kurz, mit Befehlen für Linux; Verweis für andere Systeme).
4. Was ändere ich wo? (die vorhandene Tabelle, um Links, Bild einbauen, Sponsor ändern/entfernen ergänzt; jede Zeile verweist auf ein Rezept oder auf die Kommentare in der Datei).
5. Rezepte, nach Häufigkeit, je höchstens 10–15 Zeilen:
   Text ändern und verlinken · FAQ · Fristen · Sponsor anlegen · Sponsor ändern · Sponsorenvorträge · Eckdaten und Platzhalter `wert` · Seite/Bereich freischalten, Entwurf · Aufklappbare Einträge · Rahmenprogramm · Team · Hinweis in der Leiste · Bilder · Anmeldeseite und Ticketstart, ausgebucht · Nach der Konferenz.
6. Wenn `make pruefen` meckert: Stufen, Beispiel, wo man nachfragt.

**2. `2027/REFERENZ.md` (oder `doku/referenz.md`): Nachschlagen (Ziel: 1500 Wörter)**

- Alle `wert`-Namen und `frist`-Formen (Tabellen aus Z. 141–152, 170–177).
- Felder in `konferenz.yaml` im Detail (Z. 220–228), Sponsorenfelder und Darstellung (Z. 291–308).
- Was `make pruefen` alles prüft (Z. 43–52), Editor-Tipp mit Schema (Z. 54).
- Seitenkopf und Überschriftenebenen (Z. 100–118), Bildregeln (Z. 358–368).
- Regel „keine persönlichen Daten“ (Z. 21–27).

**3. `doku/betrieb.md` (oder `ADMIN.md`): Einrichtung und Betrieb (Ziel: 800–1000 Wörter)**

- Neues Jahr (Z. 379–391), Hugo-Version (Z. 393–405), Veröffentlichen auf dem Server und 404 (Z. 412–416).
- Vorschau einrichten, Fork-Test (mit `main` statt `hugo-umstellung`), Branch-Schutz (Z. 424–454).
- Übergangsweise PHP-Übertragung mit vollständigem Aufruf (Z. 418–422), Löschdatum „bei Livegang“.

**In die Entwickler-Doku bzw. ADRs verschieben:** „Einheitliches Schriftbild“ (Z. 338–354, inklusive Handy-Werte aus ADR 0032; in der Orga-Anleitung bleibt nur der Satz aus Z. 353), technische Details zur Beta-Leiste (Z. 17).

Mit dieser Aufteilung bleibt die Anleitung für das Orgateam bei etwa 40 % der heutigen Länge, ohne dass Wissen verloren geht.
