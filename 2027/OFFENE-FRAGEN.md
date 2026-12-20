# Offene Fragen

Hier wird gesammelt, was für die Website noch geklärt werden muss. Ist eine Frage beantwortet, die Antwort an der genannten Stelle eintragen und den Punkt hier löschen.
Keine persönlichen Daten eintragen (siehe Regel in `LIESMICH.md`).

## Inhalte, die noch fehlen

- [ ] **FAQ: Kann ich mein Kind mitbringen?** Dürfen Kinder mit? Gibt es einen Eltern-Kind-Raum, Wickelmöglichkeiten oder eine Betreuung? Steht als Entwurf in `content/faq.md`.
- [ ] **FAQ: Wird auf der Konferenz fotografiert oder gefilmt?** Wer fotografiert, wofür werden die Fotos genutzt, wie zeigt man, dass man nicht fotografiert werden möchte? Steht als Entwurf in `content/faq.md`.
- [ ] **WLAN.** Auf `content/standort.md` (Abschnitt „Vor Ort“, `#wlan`) steht vorläufig „Informationen zum WLAN folgen.“; die FAQ verlinkt dorthin. Gebraucht werden Netzname und Zugang (z. B. eduroam, Gastnetz).
- [ ] **Barrierefreiheit:** Der Abschnitt steht jetzt auf `content/standort.md` (`#barrierefreiheit`), Inhalte fehlen noch. Heute steht nur „weitestgehend barrierefrei“. Gebraucht wird je Gebäude (audiMAX, Mathematikon, INF 306): stufenloser Zugang, Aufzug, barrierefreies WC, Induktionsschleife, Ruheraum, reservierte Plätze, Stream als Alternative, Ansprechperson (UX-Review O2).
- [ ] **Code of Conduct:** Gibt es einen, und wo wird er veröffentlicht? Dazu: Awareness-Kontakt per E-Mail, eine Stelle vor Ort und ein Telefon in der Konferenzwoche (UX-Review O1). `content/helfen.md` sagt öffentlich, der Kodex stehe „schon lange auf der Agenda“; den Satz anpassen, sobald es eine Antwort gibt.
- [ ] **Allergene und Unverträglichkeiten:** Wie werden Allergene beim Essen gekennzeichnet, wohin wendet man sich? Ergänzt dann die FAQ-Frage zur Verpflegung.
- [ ] **Räume und Gebäude:** Der Fahrplan nennt 17 Räume, darunter einen Hörsaal in INF 306 („HS4“) und „HS5 (TBA)“. Das Gebäude INF 306 kommt auf der Website nicht vor, das Mathematikon hat keine Adresse. Adressen, Wege zwischen den Gebäuden und ein Lageplan fehlen (UX-Review O3).
- [ ] **Online-Teilnahme:** Wie kommen Online-Teilnehmende zum Stream, und an wen wenden sie sich bei Problemen? Heute steht das nur in der FAQ; für die Konferenzwoche ist ein Kasten auf der Startseite geplant (UX-Review O5).
- [ ] **Nachlese:** Ab wann sind die Videos wirklich online (die Seite sagt es ab dem ersten Tag nach der Konferenz)? Gibt es eine Feedback-Umfrage, Folien, Fotos, und steht Ort und Termin der nächsten Konferenz fest (UX-Review O7)?
- [ ] **Für Aussteller:** Fristen für Logo und Text, Aufbau- und Anlieferzeiten, Standplan, Ansprechperson vor Ort. Heute nur in FAQ und PDF (UX-Review O8).
- [ ] **Bestellen für Arbeitgeber und Behörden:** Gibt es ein Angebot vor der Bestellung, Sammelbestellungen, Zahlung nach Freigabe, E-Rechnung (XRechnung/ZUGFeRD)? Was kann pretix davon? (UX-Review O8)
- [ ] **Weitere Seiten oder Abschnitte?** Jeweils entscheiden, ob es sie geben soll (UX-Review O8):
  - „Zum ersten Mal dabei?“: Ablauf eines Tages, Check-in, Badge, parallele Tracks, Begriffe wie BoF, Lightning Talk, Anwendertreffen.
  - Hinweise für Vortragende: Ablauf, Technik, Aufzeichnung, Ticket, Fristen.
  - Presse: Kontakt, Kurzporträt, Logos und Fotos statt nur Wiki-Verweis.
  - Kanäle zum Informiert-Bleiben (z. B. Mastodon, RSS, Newsletter): welche gibt es?
  - Englische Kurzseite (was, wann, wo, Vortragssprache, Tickets, Anreise, Kontakt).
- [ ] **Datenschutzerklärung:** Sie behandelt nur pretix und sagt pauschal „Wir speichern keine IP-Adressen“. Es fehlen die Karte (uMap), pretalx, das Video von files.fossgis.de, die Beta-Vorschau auf GitHub Pages und die Speicherung der gewählten Darstellung (hell/dunkel) im Browser (`localStorage`, nur nach Klick in der Fußzeile, keine Übertragung). Ergänzen lassen (Orga oder Vorstand, UX-Review T1).

## Fragen zu vorhandenen Texten

- [ ] **Veranstalter und Kooperationspartner:** Der Satz `veranstalter` in `data/konferenz.yaml` nennt FOSSGIS e.V. und OpenStreetMap-Community, aber nicht OSGeo, obwohl das Logo in der Reihe „Veranstalter“ steht. Ergänzen? Außerdem nennt er das Geographische Institut, das kein eigenes Logo hat (2026 stand das Logo der Abteilung dort). Gibt es eines?
- [ ] **Matrix-Raum:** In der FAQ („Kontakt zum Konferenzorgateam“) lautet der Linktext `#FOSSGIS2027:matrix.org`, der Link zeigt aber auf `#fossgis_helfen:matrix.org`. Welcher Raum gilt?
- [ ] **Teilnahmebescheinigung:** Die FAQ sagt „auf Anfrage“. Wo bzw. wie wird sie angefragt (z. B. per E-Mail an die Orga)?
- [ ] **Öffnungszeit 9–18 Uhr:** Gilt sie nur für die Garderobe oder für den ganzen Welcome Desk?
- [ ] **Preis für Beitragende (0–385 €):** Ist der Betrag auch beim Community-Ticket frei wählbar oder nur beim Einlösen eines Gutscheincodes? (`content/anmeldung/_index.md`, Abschnitt „Kostenfreies Ticket für Beitragende“)
- [ ] **Stornierung:** Anmeldung und FAQ nennen „bis 14 Tage vor der Konferenz“. Die FAQ sagt zusätzlich, ab dem Versand der Infos für Teilnehmende (04.03.) sei keine kostenfreie Stornierung mehr möglich; das liegt nach der 14-Tage-Grenze und verwirrt. Welche Regel gilt? Danach nur an einer Stelle nennen (UX-Review D2).
- [ ] **AGB, Streitbeilegung:** `content/agb.md` verweist auf die Plattform der EU-Kommission zur Online-Streitbeilegung. Diese Plattform wurde nach unserem Kenntnisstand im Juli 2025 eingestellt, und die Pflicht zum Hinweis darauf ist entfallen (noch nicht nachgeprüft). Bitte vom Vorstand oder juristisch prüfen lassen: Absatz streichen oder neu fassen? Der Satz, dass der FOSSGIS e.V. nicht an Verbraucherschlichtungsverfahren teilnimmt, ist davon unabhängig.
- [ ] **Bildungszeit:** Thüringen und Sachsen-Anhalt stehen zugleich unter „Anerkennung“ und „im Antragsverfahren“ (`content/anmeldung/bildungszeit.md`). Welcher Stand gilt?
- [ ] **Abendveranstaltung:** „Im Ticket enthalten“, zugleich Anmeldung und Kostenbeteiligung erwünscht, in den Extras „0 €, Spende“. Wie meldet man sich an, und was kostet sie? (`data/rahmenprogramm.yaml`, `data/konferenz.yaml`)
- [ ] **Call for Participation, Formate:** Wie lang ist ein Kurzvortrag in der Studi- und Azubi-Session, wie viel Zeit gibt es für ein Poster, und wann ist die Poster-Session? 2026 waren es 20 Minuten bzw. 10 Minuten je Poster, die Poster fast alle am Donnerstagvormittag; das kann 2027 anders sein. Gibt es eine Länge für das Abstract normaler Vorträge? Bekommen Auszubildende in der Studi- und Azubi-Session ein kostenfreies Ticket wie Studierende? (`data/formate.yaml`; Gutachten `doku/reviews/2026-12-20-cfp-gutachten.md`)
- [ ] **Helfen:** Wann ist Aufbau? `content/helfen.md` sagt Dienstag ab 12 Uhr, der Zeitplan auf der Programmseite Montag. Außerdem fehlt dort der Link zum Helfersystem, und die Schritte lauten nur „Diese Seite lesen“ und „Mail schreiben“; Termine für Schulung und Infotreffen fehlen (UX-Review O6).
- [ ] **Anrede und Begriffe:** Sie überall und Du nur auf Helfen? Die Apps-Seite wechselt mitten im Text. Für den Ticketshop stehen sechs Wörter (Ticketshop, Bestellsystem, Ticketsystem, Buchungssystem, Anmeldesystem, Webinterface), für das Helfersystem drei; welche sollen bleiben? (UX-Review D3)
- [ ] **Fristen prüfen:** Die Termine aus Call for Papers, FAQ, Anmeldung und Helfen stehen jetzt unter `fristen:` in `data/konferenz.yaml` und erscheinen im Text automatisch. Der Ticketstart darf anfangs nur der Monat sein, ebenso jede Frist (LIESMICH, „Fristen“). Bitte die Liste einmal durchsehen; fehlt eine Frist, Zeile ergänzen (LIESMICH, „Fristen“).
- [ ] **Dauer der Exkursion „Karten, Menschen und Wandel in Heidelberg“:** In der alten Fassung stand der Platzhalter „xx Minuten“; das Feld `dauer` in `data/rahmenprogramm.yaml` ist jetzt leer und erscheint nicht. Wie lange dauert die Tour?

## Apps-Seite (`content/programm/apps.md`)

- [ ] **Sichtbarkeit:** Die Seite ist nur aus der FAQ verlinkt, nicht von der Programmseite (2026 war sie dort verlinkt, in der alten 2027-Fassung auskommentiert). Versteckt lassen oder freischalten? Freischalten von Hand mit `draft: true` (siehe `doku/entscheidungen/0015-veroeffentlichen-von-hand.md`).
- [ ] **Bilder:** Der Satz „Hier ein paar Ansichten …“ steht ohne Bilder da. Screenshots ergänzen (die von 2026 liegen in `2026/programm/img/`) oder den Satz streichen?
- [ ] **Erklärvideo:** Es stammt aus 2026 und hat weder Untertitel noch Textfassung (Barrierefreiheit). Neues Video, Untertitel oder kurze Textfassung?

## Gestaltung und Sponsoren (aus dem Layout-Review)

- [ ] **Stornofrist für Tickets:** Die Website nennt „kostenfrei stornierbar bis 14 Tage vor der Konferenz“ (`storno_tage`, Datum berechnet: 23. Februar 2027). Die FAQ sagt zusätzlich: „Ab dem Zeitpunkt des Versandes der Informationen für Teilnehmende ist keine kostenfreie Stornierung mehr möglich.“ Dieser Versand ist am 4. März 2027 (`infos_teilnehmende`), also später. Was gilt verbindlich: 14 Tage vor Konferenzbeginn oder der Versand der Teilnehmerinfos? Die AGB nennen für Teilnehmende keine Frist.
- [ ] **Jobbörse 2027:** Noch nicht klar, ob es wieder eine Jobbörse gibt (Pinnwand im Foyer, digitale Jobbörse). Der Abschnitt auf der Startseite (`content/jobboerse.md`) ist ausgeblendet; freischalten, sobald sie feststeht. Unabhängig davon zeigt die Sponsorenseite die Stellenangebote der Sponsoren (`jobs:`).
- [ ] **Sponsorenseite für Firmen (ADR 0028):** Die Standanmeldung bis 16.02.2027 (`stand_anmeldung`) ist aus der Broschüre 2027 übernommen. Stimmt die Frist, und ist die Seite so gewollt? Die Tabelle unter „Ausstellung“ listet alle Sponsoren, mit Standnummer, falls vorhanden; das könnte künftig in der Broschüre als Leistung genannt werden. Kann man einen Stand auch ohne Sponsoringpaket buchen? Die Broschüre nennt den Stand nur als Option im Platin-, Gold- und Silberpaket (Bronze: kein Stand), die AGB sprechen aber auch von „Ausstellerpaketen“.
- [ ] **Sichtbarkeit der Sponsorenstufen:** Die Startseite staffelt die Logos jetzt vorläufig nach der Sponsoringbroschüre und den Maßen der bisherigen Website (Platin am größten, Bronze am kleinsten; ADR 0027). Die Sponsorenseite zeigt dieselbe Staffelung. Passt das? Sollen Platin-Logos auf dem Handy auch auf Unterseiten erscheinen (heute ausgeblendet)? Das ist eine Frage der Sponsoring-Gegenleistung.
- [ ] **Platinsponsoren in der Seitenleiste (vereinsintern klären):** Heute stehen die Platinsponsoren am Desktop auf jeder Seite unten in der Seitenleiste (Werbezone, ADR 0030); auf langen Seiten sieht man sie erst beim Scrollen der Leiste. Soll das dauerhaft eine exklusive Leistung des Platinpakets sein (dann auch in der Broschüre nennen)?
- [ ] **Kacheln ohne Profilseite:** Veranstalter und Medienpartner führen direkt auf fremde Websites, die übrigen auf eine Profilseite, bei gleicher Optik. Externe Ziele kennzeichnen oder für alle eine kurze Profilseite?
- [ ] **Standplan:** Auf der Sponsorenseite steht ein Beispielbild (`static/img/standplan-beispiel.svg`, Grundriss erfunden). Erstellt die Orga einen echten Plan (PNG oder SVG), und soll er auf die Website? Sonst Bild und Satz aus `content/sponsor/_index.md` entfernen.
- [ ] **Angaben aus der Dienstleisterliste zeigen?** Ist es ok, aus der Dienstleisterliste des FOSSGIS e.V. zu zitieren und die Open-Source-Projekte der Sponsoren (betreut/arbeitet mit an) auf den Profilseiten zu zeigen, mit Quellenangabe und Link? Mit wem abstimmen: Betreiber der Liste, die Firmen, oder reicht die Freischaltung durch die Orga? Bis dahin bleiben alle Vorschläge von `make dienstleister` auf `aktiv: false`.

## Handy und Barrierefreiheit (aus dem Mobil-Review)

- [ ] **Test auf echten Geräten:** Die Handy-Ansicht (ADR 0029) ist nur im Browser nachgestellt. Bitte auf einem Android-Handy und einem iPhone ansehen: Menüknopf (drei Striche) und mitlaufende Kopfzeile, „Auf dieser Seite“, Querformat, Dunkelmodus, Programmseite. Auf Android (Firefox) ist das schon getestet, auf dem iPhone noch nicht. Mit Screenreader (TalkBack, VoiceOver) ist noch nichts geprüft.
- [ ] **Gilt das Barrierefreiheitsstärkungsgesetz (BFSG) für den Ticketverkauf des Vereins?** Das Gesetz verweist auf WCAG 2.1 AA und nimmt Kleinstunternehmen aus. Die Website zielt ohnehin auf WCAG 2.2 AA; zu klären ist, ob daraus Pflichten folgen (z. B. Erklärung zur Barrierefreiheit). Keine Rechtsberatung, vereinsintern klären.

## Vor dem Veröffentlichen

- [ ] **Testdaten entfernen:** Standnummern 1–14, Lorem-ipsum-Stellenangebote und die zum Test aktivierten Vorträge in `content/sponsor/*.md`.

- [ ] **Wie oft Fahrplan und Dienstleisterliste aktualisieren?** `data/fahrplan.json` (pretalx) und `data/dienstleister.json` (Dienstleisterliste) sind Kopien, die nur beim Bauen gebraucht werden. Heute liegen sie im Repository und werden von Hand mit `make fahrplan` bzw. `make dienstleister` erneuert. Wie oft höchstens: nur von Hand vor dem Veröffentlichen, täglich, oder bei jedem Bau auf GitHub frisch geholt (dann nicht mehr im Repository, Vorschau zeigt den Stand der Quellen statt des Repositorys)? Bis zur Entscheidung bleiben beide Dateien im Repository.

- [ ] **Sitemap bei Suchmaschinen bekannt machen:** `https://fossgis-konferenz.de/robots.txt` gibt es nicht (Stand 2026-12-20). Wer den Webserver betreut: eine `robots.txt` im Wurzelverzeichnis mit der Zeile `Sitemap: https://fossgis-konferenz.de/2027/sitemap.xml` anlegen (jedes Jahr ergänzen), oder die Sitemap in der Google Search Console eintragen. Außerdem prüfen, ob der Server bei unbekannten Adressen unter `/2027/` die Seite `/2027/404.html` mit Status 404 ausliefert.

## Hinweise zur Pflege

- Reisekostenbeihilfe und Konferenzsprache stehen im Call for Papers (`content/callforpapers.md`) und in der FAQ. Bei Änderungen beide Stellen anpassen.
