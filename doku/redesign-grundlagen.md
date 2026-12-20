# Grundlagen für das Redesign: Ziel, Regeln, Vorbilder

Stand: 2026-12-19. Dieses Dokument legt fest, **woran sich das Redesign ausrichtet**. Was im Einzelnen umgebaut wird, steht in [`redesign.md`](redesign.md); Entscheidungen kommen als ADR nach `entscheidungen/`. Grundlage sind zwei unabhängige Recherchen (Regeln und Best Practices; Vergleich von neun Konferenz-Websites) und die bisherigen Reviews in `reviews/`.

Kennzeichnung der Quellen: **[Norm]** Richtlinie oder Norm, **[Daten]** Studie oder Messung, **[Fachmeinung]** anerkannte Praxis ohne harte Daten.

## 1. Ziel

Die Website ist eine **Hilfe**: Besucherinnen und Besucher mit sehr unterschiedlichen Anliegen finden ihre Information so schnell wie möglich.

- „Wenige Klicks“ heißt in der Praxis **eindeutige Wegweiser**: Die Drei-Klick-Regel ist nicht belegt; entscheidend ist, dass jeder Link erkennbar zum Ziel führt (Information Scent). [Daten] <https://www.nngroup.com/articles/3-click-rule/>, <https://www.nngroup.com/articles/information-scent/>
- Gebaut wird nach den **Hauptaufgaben der Besucher** (Top Tasks), nicht nach dem Aufbau der Orga. [Fachmeinung] <https://gerrymcgovern.com/books/top-tasks-a-how-to-guide/>

### Hauptaufgaben je Phase (Entwurf, an diesen wird gemessen)

| Phase | Aufgaben |
|---|---|
| alle | Wann und wo ist die Konferenz? · Programm ansehen · Anreise und Unterkunft · Kontakt finden |
| `vor` | Vortrag einreichen und Fristen kennen · Ab wann gibt es Tickets, was kosten sie? · Als Firma Sponsor werden · Helfen |
| `shop` | Ticket kaufen (ermäßigt, online, Workshops) · Bildungszeit/Freistellung begründen · Stand buchen |
| `woche` | Raum, Fahrplan, Stream, WLAN finden · Was ist heute abends? · Hilfe vor Ort |
| `nach` | Aufzeichnungen ansehen · Tagungsband · Nächste Konferenz |

## 2. Vorgaben

- **Gestaltung des Vereins:** Die AG Öffentlichkeitsarbeit stellt auf <https://www.fossgis.de/presse/> Logos (orange, Graustufen, weiß, mit Slogan „Wir spielen mit offenen Karten“), den Kompass (orange, weiß) und ein „Logo – Anwendungsrichtlinien“ (PDF, Stand 2023-12-05) bereit. Das Manual regelt nur das **Vereinslogo**, keine Schrift und kein Layout; es nennt sich selbst „flexibel“ mit „genügend kreativer Freiheit“. Daraus folgt:
  - **FOSSGIS-Orange `#EE7F00`** (HKS 6 K, RGB 238/127/0) ist die Vereinsfarbe; dazu die Grautöne `#737373`, `#646464`, `#5a5a5a` und Weiß. Unsere Variablen `--orange` und `--stone` entsprechen schon `#EE7F00` und `#737373`.
  - **Orange ist keine Textfarbe:** `#EE7F00` auf Weiß hat nur etwa 2,9:1 Kontrast (WCAG verlangt 4,5:1). Für Text bleibt das dunklere `--orange-text`; das Orange selbst nur für Flächen, Linien und das Logo.
  - **Logo:** nur in den vier Farbvarianten, nicht verzerren, nicht schräg, nicht pixelig, vollständig, nicht vor unruhigem oder unpassendem Hintergrund; invertiert (weiß auf Orange) ist erlaubt. Rundum Schutzraum einhalten (im Manual als Maß „x“ eingezeichnet). Mindestbreite 4 cm – für den Bildschirm sinngemäß etwa **150 CSS-Pixel**; auf dem Handy zeigt die Startseite das Vereinslogo heute mit höchstens 130 px (`.logoband`), das ist im Redesign anzupassen.
  - **Kompass** darf einzeln stehen (wie in der Hinweis-Box), aber **nicht gedreht** werden.
  - Das Konferenzlogo des Jahrgangs (z. B. Heidelberg 2027) ist ein eigenes Zeichen und vom Manual nicht erfasst.
  - Eine Hausschrift gibt es nicht; die Systemschriften der Website (Regel 9) stehen damit nicht im Widerspruch.
- **Barrierefreiheit:** Ziel ist **WCAG 2.2 AA**. BITV 2.0 gilt nur für öffentliche Stellen, ist aber ein guter Maßstab. Ob das Barrierefreiheitsstärkungsgesetz den Ticketverkauf erfasst, ist offen (Ausnahme für Kleinstunternehmen; der Shop läuft über pretix); geklärt wird das in `2027/OFFENE-FRAGEN.md`, nicht im Design. [Norm] <https://www.w3.org/TR/WCAG22/>, <https://www.gesetze-im-internet.de/bitv_2_0/>
- **Bestehende Entscheidungen** gelten weiter, solange sie nicht durch eine neue ADR abgelöst werden, insbesondere: gleiches Menü in allen Phasen (0020; im Branch ausgenommen: Menüpunkt „Call for Participation“ nur während der Einreichung, siehe `redesign.md`), Veröffentlichen von Hand (0015), pretalx-Widget unverändert (0013), Handy-Kopfzeile (0029; im Branch ergänzt durch die mitlaufende Kopfzeile, siehe `redesign.md`), Seitenleiste am Desktop (0030), Pflegegrundsätze aus `CLAUDE.md` (eine Datei je Sache, keine doppelten Angaben, Farben und Größen nur über Variablen).

## 3. Leitregeln (Prüfliste für jede Änderung)

1. **Hauptaufgabe zuerst:** Die Startseite zeigt ganz oben Datum, Ort und die 1–2 Hauptaufgaben der aktuellen Phase. Menü und Aufbau bleiben in allen Phasen gleich. [Fachmeinung] <https://www.nngroup.com/articles/top-ten-guidelines-for-homepage-usability/>
2. **Wegweiser statt Rubriken:** Menüpunkte, Überschriften und Links sagen, was dahinter kommt; das wichtigste Wort steht vorn, kein Orga-Jargon. [Daten] <https://www.nngroup.com/articles/first-2-words-a-signal-for-scanning/>
3. **Wenige Hauptpunkte:** Das Menü hat wenige, klar unterscheidbare Punkte; Selteneres steht gegliedert in der Fußzeile. Keine Mega-Menüs.
4. **Jede Information an genau einer Stelle,** dort, wo die Frage entsteht. Die FAQ ist kein Sammelbecken, sondern ein Register mit kurzen Antworten und Link auf die Fachseite; Werte kommen weiter über `{{% wert %}}` und `{{% frist %}}`. [Norm] <https://www.gov.uk/guidance/content-design/writing-for-gov-uk>
5. **Klartext:** kurze Sätze (Richtwert unter 25 Wörtern), ein Gedanke je Satz, einheitliche Anrede, Überschriften als Aufgabe oder Antwort („Ticket kaufen“, „Anreise mit der Bahn“).
6. **Text statt Bild:** Datum, Ort, Preise und Fristen stehen als Text im HTML, nie nur in einem Bild oder Banner.
7. **Wenige feste Bausteine** aus einer Musterseite, keine Sonderlösung je Seite. Vorbilder für Muster und ihren Forschungsstand: GOV.UK Design System, KERN UX-Standard (deutschsprachig). Übernommen werden Muster, nicht die Optik. [Norm] <https://design-system.service.gov.uk/>, <https://www.kern-ux.de>
8. **Handy zuerst:** Reihenfolge und Inhalt werden für schmale Bildschirme festgelegt; Reflow bei 320 px, Tippziele mindestens 24 px (Ziel 44 px), Zoom bis 200 %. [Norm] WCAG 1.4.10, 2.5.8
9. **Leicht:** Systemschriften, Bilder mit Maßen und passender Größe, JavaScript nur wo nötig; alles Wesentliche funktioniert ohne JavaScript. Core Web Vitals im grünen Bereich (LCP ≤ 2,5 s, CLS ≤ 0,1). [Daten] <https://web.dev/articles/vitals>
10. **Prüfen mit Menschen:** Vor größeren Änderungen ein Aufgabentest mit etwa 5 Personen, ein Tree Test (Menü als Text) oder ein First-Click-Test. Wiederkehrende Fragen an die Orga-Adresse sind eine Fehlerliste für die Website. [Daten] <https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/>, <https://www.nngroup.com/articles/tree-testing/>, <https://measuringu.com/first-click/>

## 4. Vorbilder: was andere Konferenzen gut und schlecht machen

Untersucht im Browser bei 412 × 915 px: FOSDEM, State of the Map 2026, FOSS4G 2026, PyCon DE 2026, PyCon US 2026, re:publica, CCC-Congress, AGIT, Kieler Linuxtage.

### Übertragbare Muster

| Muster | Vorbild | Für FOSSGIS |
|---|---|---|
| Datum, Ort und Kennzeile als Text im ersten Bildschirm | FOSDEM, PyCon US | haben wir; beibehalten |
| 4–6 Hauptpunkte oben, gegliederte Fußzeile für den Rest | FOSDEM (4 oben, 13 unten) | heute 8 Menüpunkte; prüfen (siehe 5) |
| **Fristenseite mit Kalender-Abo (iCal)** | FOSDEM „Key Dates“, AGIT „Termine“ | direkt aus `fristen:` in `konferenz.yaml` erzeugbar |
| Preise mit Fristen in einer Tabelle | AGIT „Anmeldung“ | Preistabelle bleibt |
| Erster Absatz der Startseite wechselt je Phase, „danach“: Dank, Aufzeichnungen, nächstes Jahr | State of the Map, FOSS4G | passt zu den Phasen (0023) |
| Eigene Startseite für die Konferenzwoche: Fahrplan, Räume, Streams, Hilfe | CCC-Congress | Phase `woche` gibt es schon |
| Programm direkt zu pretalx verlinken statt nachbauen | PyCon DE | entspricht 0013 |
| „Praktisches“ auf einer Seite: Anreise, WLAN, Garderobe, Infotheke, Verhaltenskodex | FOSDEM, PyCon US | Vorbild für die Seite „Vor Ort“ (O4) |
| Menügruppen nach Aufgabe oder Zielgruppe („Mitmachen“, „Service“) | Kieler Linuxtage, CCC | Vorbild für die Fußzeile |
| Seite zu Bildungszeit / Freistellung | CCC, PyCon US | haben wir (`anmeldung/bildungszeit`) |

### Anti-Muster

- Datum und Ort nur im Bannerbild (AGIT, Kieler Linuxtage).
- Video oder Großbild als Aufmacher auf dem Handy, mehrere MB (re:publica 4,1 MB, FOSS4G 3,6 MB).
- Mega-Menüs mit 45–60 Links (FOSS4G, PyCon US).
- Blog-Chronik als Startseite, Altes oben (Kieler Linuxtage).
- Wichtige Ziele nur in der Fußzeile (Tickets bei State of the Map, Sponsoring bei FOSDEM).
- Menüsymbol ohne Wort, Menülinks unter 24 px, seitlicher Überlauf (mehrere Seiten).

Zum Vergleich die PHP-Live-Seite 2027: Datum und Ort gut sichtbar, aber die Überschrift erst bei 442 px, 2,6 MB fast nur Bilder, kein `<main>` und kein `lang`. Die Hugo-Fassung hat Letzteres schon behoben (0029, Bildmaße).

## 5. Was daraus für FOSSGIS folgt

**Passt direkt** (statisch, wenig Pflege, Daten vorhanden): Fristenseite mit iCal aus `fristen:`; Startseite je Phase mit eigenem ersten Absatz; Seite „Vor Ort“ für die Konferenzwoche; Fußzeile nach Aufgaben gegliedert; Bilder klein halten.

**Zu entscheiden** (Konflikt mit bisherigen Festlegungen):

- **Anzahl der Menüpunkte:** Heute 8 (Programm, Rahmenprogramm, Anmeldung, Standort, Helfen, Sponsoren, Team, FAQ). Vorbilder und Regel 3 sprechen für weniger; ADR 0025 hat die Benennung bewusst beibehalten. Prüfen per Tree Test, bevor etwas geändert wird. *Im Branch entschieden (2026-12-19): Variante A, die acht Punkte bleiben; kein Tree Test.*
- **Rolle der FAQ:** Regel 4 (GOV.UK: FAQ vermeiden) gegen den Nutzen einer Sammelstelle (PyCon DE, re:publica). Vorschlag: FAQ als Register mit Kurzantwort und Link, Inhalte wandern auf die Fachseiten (deckt sich mit S6/D4 aus dem UX-Review).

**Passt nicht:** Mega-Menüs, Aufmacher-Videos, Fotos der Vortragenden auf der Startseite (Gewicht, Bildpflege, Personendaten), Blog-Startseite, Ticketseite nur mit eingebettetem Shop ohne sichtbare Preise, nachgebaute Lagepläne (Räume erst mit Geodaten, 0025).

## 6. Quellen

Regeln und Best Practices: NN/g (Drei-Klick-Regel, Information Scent, Menüs, Startseiten, Suche, Mobile-first, Tree Testing, 5 Nutzer), Top-Task-Methode, GOV.UK Design Principles, Content Design und Design System, KERN UX-Standard, USWDS Design Principles, WCAG 2.2, BITV 2.0, DIN SPEC 33429 (Leichte Sprache), web.dev Core Web Vitals, MeasuringU First Click. Links jeweils im Text.

Konferenz-Websites (gelesen am 2026-12-19): <https://fosdem.org/2027/>, <https://2026.stateofthemap.org/>, <https://2026.foss4g.org/en/>, <https://2026.pycon.de/>, <https://us.pycon.org/2026/>, <https://re-publica.com/de>, <https://events.ccc.de/congress/2026/>, <https://agit.at/de/>, <https://www.kieler-linuxtage.de/>.

Nicht geprüft: Desktop-Ansicht der Vorbilder im Detail, Screenreader, echte Geräte.
