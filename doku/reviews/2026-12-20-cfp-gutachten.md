# CfP-Seite: zwei Gutachten zur Textwand (2026-12-20)

Zwei unabhängige Gutachten zu `2027/content/callforpapers.md` (rund 1.900 Wörter, 10 Abschnitte): A aus Sicht Content Design (Texte), B aus Sicht Informationsarchitektur, Interaktion und Barrierefreiheit. Beide haben nichts geändert. Vorgabe: übersichtlicher, ohne Informationen zu verlieren. Die Richtlinien hat Gutachten A aus Fachkenntnis zitiert, nicht nachrecherchiert; vor einer Übernahme in Doku einzeln prüfen.

## Befund (beide übereinstimmend)

- Die Seite folgt dem alten Ausschreibungstext, nicht den Fragen der Lesenden. Was zuerst gesucht wird (bis wann, welches Format, wie lang, gibt es ein Ticket), steht weit unten oder im Fließtext; „Termine und Fristen“ ist der letzte Abschnitt.
- Doppelt: Ende der Einreichung drei- bis viermal, „keine Verlängerung“ dreimal, E-Mail an das Programmkomitee dreimal, „neue Vortragende willkommen“ zweimal, Rolle des Community Votings zweimal.
- Vergleichbare Angaben (Format, Dauer, Ticket; Fristen) stehen als Prosa statt als Tabelle oder Liste.
- Der Academic Track ist auf vier Stellen verteilt (Einreichungstypen, Termine, Review-Liste, Tagungsband).
- Die zwei Personenlisten (18 und 7 Einträge) nehmen viel Platz, sind aber für die wenigsten entscheidend.

## Vorschläge, nach Übereinstimmung geordnet

| Nr. | Vorschlag | A | B | Richtlinie (laut Gutachten) | Aufwand |
|---|---|---|---|---|---|
| 1 | „Auf einen Blick“ direkt nach der Einleitung: Frist, pretalx-Konto, vor Ort, Sprache, Aufzeichnung, Ticket, Kontakt | hoch | hoch | NN/g Inverted Pyramid, F-Pattern; GOV.UK Summary list; WCAG 1.3.1 | Redaktion gering, etwas CSS |
| 2 | Termine und Fristen nach oben, als Tabelle bzw. Zeitleiste mit Datum vorn; Spalte „Für wen“; vergangene Fristen als Text gekennzeichnet | hoch | hoch | GOV.UK Tables, Step by step; WCAG 1.3.1, 1.4.1 | statisch gering, als Partial aus `fristen:` mittel |
| 3 | Einreichungstypen als Vergleichstabelle (Format, Dauer, Ticket-Gutschein), Beschreibungen darunter oder aufklappbar (`frage`) | hoch | hoch | GOV.UK Tables; NN/g Progressive Disclosure; WCAG 1.3.1, 1.4.10 | Redaktion mittel, Vorlage gering |
| 4 | Personenlisten aufklappbar mit Anzahl („Programmkomitee (18 Personen)“), Anker `#PKO` erhalten | niedrig | hoch | NN/g Progressive Disclosure; WCAG 2.4.6 | gering (`frage`) |
| 5 | Bewertungskriterien teilen: „Voraussetzungen“ (sonst keine Annahme) und „Das erhöht Ihre Chancen“ | hoch | mittel | ISO 24495-1 (Plain Language); NN/g Scannability | nur Redaktion |
| 6 | Grundsätze und Veröffentlichung zusammenlegen: vor Ort, Sprache, Aufzeichnung mit Widerspruch, CC BY 4.0, was veröffentlicht wird | mittel | mittel | GOV.UK Summary list | nur Redaktion |
| 7 | Kontakt einmal deutlich (Kasten oben und unten), sonst Linktext „E-Mail an das Programmkomitee“ statt dreimal „per E-Mail“ | mittel | mittel | WCAG 2.4.4, 3.2.6 | gering |
| 8 | Academic Track als eigener Abschnitt mit Ablauf in vier Schritten (Abstract, Full Paper, Begutachtung, Tagungsband) | hoch | – | GOV.UK Step by step | Redaktion |
| 9 | „Über die Konferenz“ ans Ende; OSM-Samstag und Community Sprint als „Nicht über diesen Aufruf“ zu den Formaten | niedrig | niedrig | – | gering |
| 10 | Lange Sätze kürzen, Workshop-Anforderungen als Checkliste | mittel | niedrig | GOV.UK (kurze Sätze); Hamburger Verständlichkeitsmodell; WCAG 3.1.5 | Redaktion |
| 11 | Themenliste auf dem Desktop mehrspaltig | – | mittel | – | Vorlage gering |
| 12 | Wegweiser-Kasten für Studierende und Auszubildende (Studi-Session, Call for Students, Poster, Ticket, Reisekosten) | mittel | – | GOV.UK: nach Nutzerbedarf gliedern | gering |
| 13 | Überschriften aufgabenbezogen („Formate“, „Was nach einer Zusage passiert“, „Ticket und Reisekosten“) | niedrig | – | WCAG 2.4.6 | gering |
| 14 | Englische Begriffe mit `lang="en"` auszeichnen (single blind, Birds of a Feather) | – | niedrig | WCAG 3.1.2 | Shortcode nötig |

## Gliederung (zusammengeführt)

1. Titel, Einleitung in zwei Sätzen
2. Statuskasten nach Zeitraum (offen mit Knopf „Jetzt bei pretalx einreichen“ und „Meine Einreichungen“; Voting; geschlossen)
3. Auf einen Blick
4. Termine und Fristen
5. Formate (Tabelle, Einzelheiten, Workshop-Checkliste, „Nicht über diesen Aufruf“, „Etwas anderes?“)
6. Academic Track (Schritte, Gutachtende aufklappbar)
7. Themen
8. Bewertung (Voraussetzungen, Pluspunkte, was „frei“ heißt)
9. Neu im Vortragen? (Vielfalt, Ermutigung)
10. Was nach einer Zusage passiert (vor Ort, Sprache, Aufzeichnung, Lizenz)
11. Ticket und Reisekosten
12. Programmkomitee (aufklappbar)
13. Über die Konferenz
14. Fragen? (Kontakt, Knopf solange offen)

## Risiken

- Eingeklapptes wird übersehen: Dauer und Ticket müssen in der sichtbaren Tabelle stehen, nur Nachschlagewissen einklappen.
- `<details>` wird nicht in jedem Browser von der Seitensuche geöffnet und beim Drucken nicht mitgedruckt; Druckregel vorsehen.
- Tabellen auf 320 px Breite (WCAG 1.4.10): höchstens drei schmale Spalten, sonst Karten.
- Ein Link auf `#PKO` öffnet eine eingeklappte Liste nur mit Script.

## Was bleiben soll

Zeitabhängige Kästen über `zeitraum`; Fristen und Preise aus `konferenz.yaml`; die nummerierten Voting-Schritte; Sie-Ansprache und Einladung an neue Vortragende; klare Aussagen (keine Verlängerung, Konto nötig, kein Honorar, 0 € bis Ticketpreis, Aufzeichnung mit Widerspruch, nur vor Ort); erklärte Fachbegriffe; stabile Anker `#CfP`, `#CV`, `#PKO`, `#konferenz`.

## Offene Fragen an das Orgateam

- Bekommt ein Vortrag im Academic Track denselben Ticket-Gutschein wie ein normaler Vortrag? (beide Gutachten)
- Wie lang ist ein Kurzvortrag in der Studi-/Azubi-Session? (schon in `OFFENE-FRAGEN.md`)
- Wann ist die Poster-Session?
- Gibt es eine Länge für das Abstract bei normalen Vorträgen?
- Wie viele Einreichungen pro Person sind erlaubt?
- Bekommen Azubis in der Studi-/Azubi-Session ein Ticket wie Studierende?
- Satz „Wegen des positiven Feedbacks … bleibt dieses Format erhalten“: behalten oder streichen?

## Antworten und Umsetzung (2026-12-20)

- Academic Track bekommt denselben Ticket-Gutschein wie ein Vortrag; eingetragen.
- Poster-Session: wechselt von Jahr zu Jahr, meist Donnerstag (2026: fast alle am Donnerstagvormittag, 10 Minuten je Poster). Nicht auf die Seite geschrieben, offen in `OFFENE-FRAGEN.md`.
- Länge des Abstracts und Ticket für Auszubildende: unbekannt, offen in `OFFENE-FRAGEN.md`.
- Einreichungen pro Person: keine Regel; nichts auf die Seite.
- Satz zum positiven Feedback beim Workshop bleibt.
- Quellen der Gutachten werden ohne Nachprüfung nicht in die Doku übernommen.

Umgesetzt (Punkte 1–7 und 9 der Tabelle, dazu 8 und 11 teilweise):

- Neue Reihenfolge: Einleitung, Statuskasten nach Zeitraum (vor Beginn, Einreichen mit Knopf, Voting, geschlossen), Auf einen Blick, Termine und Fristen, Formate, Themen, Bewertung (mit „Wer bewertet?“), Neu im Vortragen?, Rahmenbedingungen, Ticket und Reisekosten, Über die Konferenz, Fragen?.
- Neue Shortcodes `zeitleiste` (Termine mit „vorbei“ und „läuft“) und `ueberblick` (Begriff und Wert); Partial `frist-datum.html` für beide und `zeitraum`.
- Formate als Tabelle (Format, Dauer, Ticket), Beschreibungen aufklappbar; Academic Track mit Ablauf in vier Schritten im Aufklappeintrag.
- Personenlisten aufklappbar mit Anzahl; Anker `#PKO` bleibt am Abschnitt „Wer bewertet?“.
- Kontakt ausgeschrieben nur in „Auf einen Blick“ und „Fragen?“, sonst Verweis auf `#kontakt`.
- Themen auf dem Desktop zweispaltig (`{.spalten}`).
- Nebenbei behoben: Ein Abschnitt `###` lief bis zur nächsten `###` weiter, auch über `##` hinweg (`layouts/partials/aufbereiten.html`); jetzt endet er an der nächsten `##`. Betraf nur die CfP-Seite.
- `make pruefen` erkennt Fristen jetzt auch in `zeitraum` und `zeitleiste` als genutzt.
- Aufzeichnung genauer (Antwort Orgateam): Standard ist Stream und Aufzeichnung (Videos u. a. media.ccc.de, TIB AV-Portal). Gründe dagegen schon bei der Einreichung angeben. Der Hinweis, dass ein aufzeichenbarer Vortrag bevorzugt werden kann, steht auf Wunsch nicht auf der Seite. Kurzfassung in „Auf einen Blick“, ausführlich unter „Rahmenbedingungen“.
