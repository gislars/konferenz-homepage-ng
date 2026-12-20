# Informationsarchitektur: Hauptaufgaben, Menü-Varianten, Tree Test

Stand: 2026-12-19, Arbeitsdokument für das Redesign (Branch `redesign`). Grundlage: [`redesign-grundlagen.md`](redesign-grundlagen.md). Ergebnis soll eine Entscheidung über das Menü sein, festgehalten als ADR (löst ggf. [0025](entscheidungen/0025-menue-und-raeume-bleiben.md) ab). Hier geht es nur um Struktur und Benennung, nicht um Gestaltung.

**Stand im Branch (2026-12-19):** Variante A ist gewählt (Menü bleibt, nur Lücken schließen). Der Tree Test ist abgeschafft; Abschnitt 4 und 5 bleiben nur als Beleg für die Beobachtungen aus dem Probelauf stehen.

## 1. Bestand

**Menü (8 Punkte):** Programm · Rahmenprogramm · Anmeldung · Standort · Helfen · Sponsoren · Team · FAQ
**Fußzeile:** Impressum · AGB · FAQ · Datenschutzerklärung · Alle FOSSGIS-Konferenzen
**Startseite:** Datum/Ort, Veranstalter, Konferenzwoche, „Dabei sein“ (Teilnehmen, Helfen, Sponsern), je Phase „Während der Konferenz“ bzw. „Nachlese“, Sponsoren.

| Seite | Inhalt (Abschnitte) | im Menü |
|---|---|---|
| Programm | Programm im Überblick, Fahrplan (pretalx), Links zu Vortragenden und Call for Participation | ja |
| Programm › Apps | Fahrplan-App, QField-App | nein (Link auf Programm) |
| Call for Participation | Community Voting, Themen, Einreichungstypen, Bewertung, Fristen, Programmkomitee | **nein** |
| Rahmenprogramm | Abendveranstaltungen, Exkursionen je Tag | ja |
| Rahmenprogramm › Exkursionen | Angebote, Kontakt | nein |
| Anmeldung | Ticket aussuchen, Extras, Bestellen, Nach der Bestellung | ja |
| Anmeldung › Bildungszeit | Antrag beim Arbeitgeber | nein |
| Standort | Konferenzort, Anreise, Unterkünfte | ja |
| Helfen | Helfen vorab und vor Ort | ja |
| Sponsoren | Sponsor werden, Ausstellerstand, Fristen, Aussteller, Stellen, Logos | ja |
| Team | Personen | ja |
| FAQ | 57 Fragen in 10 Gruppen | ja |
| AGB, Datenschutz | Recht | Fußzeile |

**Befunde:**
- Der **Call for Participation** ist von keinem Menüpunkt und nicht von der Startseite aus erreichbar, nur über eine Linkliste auf „Programm“ (2 Klicks, schwacher Wegweiser).
- **WLAN, Garderobe, Hilfe vor Ort, Barrierefreiheit, Fundsachen** stehen nur in der FAQ unter „Zugang“, nicht bei „Standort“.
- **Rahmenprogramm** und **Programm** sind zwei Menüpunkte für eng verwandte Inhalte.
- **Team** ist für Besucher selten eine Aufgabe, steht aber gleichrangig im Menü.

## 2. Hauptaufgaben (geschärft)

Beleg für tatsächliche Nachfrage sind die Fragen der FAQ (gesammelt aus Anfragen an die Orga): Tickets, Bezahlung und Rechnung 21, Zugang und vor Ort 9, Sponsoren und Aussteller 9, Allgemeines 8, Helfen 4, Workshops 4, Presse und Medien 2.

| # | Aufgabe | Phase | heute (Klicks ab Start) |
|---|---|---|---|
| A1 | Wann und wo ist die Konferenz? | alle | 0 |
| A2 | Was kostet ein Ticket, welches passt (ermäßigt, online, Workshops)? | vor, shop | 1 |
| A3 | Ticket kaufen | shop | 1 |
| A4 | Programm / Fahrplan ansehen | alle | 1 |
| A5 | Anreise und Unterkunft | vor, shop | 1 |
| A6 | Vortrag einreichen, Fristen | vor | 2 |
| A7 | Bezahlung, Rechnung, Bestellung ändern | shop | 1 + Suche in FAQ |
| A8 | Als Firma Sponsor oder Aussteller werden | vor, shop | 1 |
| A9 | Helfen | vor, shop | 1 |
| A10 | Vor Ort: WLAN, Raum, Hilfe, Garderobe | woche | 1 + Suche in FAQ |
| A11 | Was ist abends los? | shop, woche | 1 |
| A12 | Aufzeichnungen ansehen | nach | 1 |
| A13 | Bildungszeit beantragen | shop | 2 |

**Zu bestätigen:** Fehlt eine Aufgabe, ist eine überflüssig? Welche zwei Aufgaben je Phase gehören ganz oben auf die Startseite? Vorschlag: `vor` A6 und A2 · `shop` A3 und A4 · `woche` A4 und A10 · `nach` A12 und „Nächste Konferenz“.

## 3. Menü-Varianten

Alle Varianten: gleiches Menü in allen Phasen (0020), Startseite zeigt die Hauptaufgaben der Phase, Fußzeile mit Impressum, AGB, Datenschutz, Alle FOSSGIS-Konferenzen. Unterseiten erscheinen am Desktop unter dem aktiven Menüpunkt (wie heute die Abschnitte, 0030) und auf jeder Bereichsseite als Liste.

### Variante A: heute (8 Punkte) – gewählt

Programm · Rahmenprogramm · Anmeldung · Standort · Helfen · Sponsoren · Team · FAQ
Nur Lücken schließen: Call for Participation als eigener Menüpunkt während der Einreichung (zuerst als Unterseite von „Programm“ geplant, geändert am 2026-12-20, siehe `redesign.md`); WLAN, Hilfe, Garderobe, Barrierefreiheit zusätzlich auf „Standort“.

### Variante B: nach Aufgaben (5 Punkte)

| Menüpunkt | enthält |
|---|---|
| **Programm** | Fahrplan, Rahmenprogramm und Abendveranstaltungen, Exkursionen, Apps |
| **Tickets** | Preise und Leistungen, Bestellen, Bezahlung und Rechnung, Bildungszeit |
| **Vor Ort** | Konferenzort, Anreise, Unterkünfte, WLAN, Barrierefreiheit, Hilfe, Garderobe |
| **Mitmachen** | Vortrag einreichen (Call for Participation), Helfen, Sponsor und Aussteller werden |
| **Fragen** | FAQ als Register, Kontakt |

Fußzeile zusätzlich: Team, Sponsoren (Logowand), Presse.

### Variante C: nach Zielgruppen (6 Punkte)

| Menüpunkt | enthält |
|---|---|
| **Programm** | Fahrplan, Rahmenprogramm, Exkursionen, Apps |
| **Teilnehmen** | Tickets, Bezahlung, Bildungszeit, Anreise, Unterkunft, Vor Ort |
| **Vortragen** | Call for Participation, Fristen, Academic Track, Programmkomitee |
| **Helfen** | Helfen vorab und vor Ort |
| **Sponsoring** | Sponsor werden, Ausstellerstand, Aussteller, Stellen, Logos |
| **FAQ** | Register, Kontakt |

Fußzeile zusätzlich: Team, Presse.

### Abwägung (vor dem Test)

| | A | B | C |
|---|---|---|---|
| Menüpunkte | 8 | 5 | 6 |
| Umbau | klein | groß (Seiten neu schneiden) | mittel |
| CfP erreichbar | 2 Klicks (Unterseite) | 2 („Mitmachen“) | **1** |
| Vor-Ort-Infos | Standort + FAQ | **1 Ort** | unter „Teilnehmen“ |
| Risiko | bleibt unübersichtlich | „Mitmachen“ ist ein Sammelbegriff (schwacher Wegweiser) | „Teilnehmen“ wird groß |

## 4. Tree Test (abgeschafft)

Ein Tree Test prüft nur Struktur und Benennung: Testpersonen sehen das Menü als aufklappbaren Textbaum, ohne Gestaltung, und zeigen für jede Aufgabe, wo sie suchen würden. Gemessen wird: richtig gefunden, erster Klick richtig, Umwege.

- **Werkzeug:** [`tree-test/index.html`](tree-test/index.html) – eine einzelne Datei, im Browser öffnen, keine Installation. Am Ende speichert die Testperson das Ergebnis als Textdatei und legt sie in einem Nextcloud-Ordner ab (Freigabe „Dateien ablegen“, Link in `ABLAGE` oben im Skript). Automatisches Hochladen geht nicht: Die Nextcloud erlaubt keine Uploads von fremden Adressen (CORS, geprüft am 2026-12-19).
- **Ablauf:** Jede Person testet **nur eine Variante** (sonst lernt sie die Aufgaben). 3–5 Personen je Variante; nicht helfen, nur zuschauen; Ergebnistext einsammeln.
- **Testpersonen:** möglichst Menschen, die die Seite nicht pflegen: Teilnehmende früherer Jahre, Vortragende, jemand aus einer Sponsorfirma.
- **Auswertung:** je Aufgabe Erfolgsquote und erster Klick; eine Variante gewinnt, wenn sie bei den Hauptaufgaben der Phasen deutlich besser ist. Ergebnis hier eintragen, danach ADR.

### Aufgaben im Test

1. Sie möchten wissen, was ein ermäßigtes Ticket kostet.
2. Sie haben einen Vortrag zu QGIS und wollen ihn einreichen. Bis wann geht das?
3. Sie sind auf der Konferenz und suchen das WLAN-Passwort.
4. Sie brauchen für Ihre Buchhaltung eine Rechnung mit geänderter Adresse.
5. Ihre Firma möchte einen Stand in der Ausstellung.
6. Sie suchen ein Hotel in der Nähe.
7. Sie möchten wissen, was am Mittwochabend stattfindet.
8. Sie wollen bei der Konferenz mithelfen.
9. Sie möchten Ihrem Arbeitgeber Bildungszeit für die Konferenz beantragen.
10. Sie sitzen im Rollstuhl und möchten wissen, ob alle Räume erreichbar sind.

## 5. Ergebnisse

| Lauf | Variante | richtig | erster Klick richtig | Zeit gesamt | Testperson |
|---|---|---|---|---|---|
| 1 (2026-12-19) | C | 7/10 | 9/10 | 142 s | Orga (kennt die Seite; Probelauf, zählt nicht für die Entscheidung) |

**Fehler im Lauf 1:**

- **3 WLAN** → „FAQ › Allgemeines“: richtig nach FAQ, falsche Gruppe. Der Begriff „Zugang“ trägt das WLAN nicht.
- **6 Hotel** → „Teilnehmen › Anreise“: Nachbarpunkt; auf der echten Seite stehen Anreise und Unterkünfte zusammen, also kein echter Fehlweg.
- **9 Bildungszeit** → „FAQ › Allgemeines“: unter „Teilnehmen“ nicht erwartet; die Unterseite hat keinen Wegweiser.

**Beobachtung:** 4 von 10 Antworten landeten in der FAQ, obwohl die Fachseite ebenfalls ein Ziel war. Die FAQ ist offenbar die erste Anlaufstelle für Einzelfragen. Das stützt den Vorschlag, sie als Register mit Kurzantwort und Link zu führen; ihre Gruppen müssen dann nach den Begriffen der Besucher heißen (z. B. „Vor Ort und WLAN“ statt „Zugang“).
