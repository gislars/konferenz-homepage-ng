# Review der Seite „Call for Participation“: Nutzerfreundlichkeit

Stand: 2026-12-20 (CfP und Community Voting vorbei). Geprüft wurden `content/callforpapers.md` und die gerenderte Seite, unabhängig von den bisherigen Reviews: eigener Bau, headless Chromium bei 1280 und 375 px, jeweils mit `?cfp=offen` und `?cfp=zu`. Im Repository wurde dabei nichts geändert. Zielgruppen: Einreichende (vor allem Erstvortragende), Community beim Voting, Nachlesende.

Kennzeichnung: **[V]** Vorlage/Technik, **[O]** Inhalt, den das Orgateam liefern oder entscheiden muss.

## Hoch

**C1. Die Seite kennt keinen Zeitbezug; das Voting steht oben.** [V] [O]
Der Inhalt ist bei offenem und geschlossenem CfP gleich. Die erste Überschrift ist „Community Voting“ (Voting erst nach dem CfP), die Ausschreibung heißt „… zum Nachlesen“ auch während der Einreichung, und der Schlusssatz „Hier geht es zur Einreichung … bis …“ bleibt nach der Frist stehen.
Vorschlag: Reihenfolge nach Zeitraum: während des CfP oben Kurzinfo mit Knopf; während des Votings (Fristen `voting_start`/`voting_ende`) oben das Voting; danach Hinweis „Einreichung geschlossen“, Voting ausblenden oder als beendet zeigen.

**C2. Der Weg zum Einreichen ist schwer zu finden, vor allem auf dem Handy.** [V] [O]
Auf der Seite gibt es keinen Knopf; der erste Link zu pretalx steckt in einem fetten Satz am Ende eines Abschnitts (Desktop etwa 1290 px), der zweite ganz am Ende. Auf dem Handy ist die Seite etwa 12.800 px lang, der Knopf „Vortrag einreichen“ aus dem Status steht erst nach dem Inhalt. In der Seitenleiste ist „Vortrag einreichen“ nur Zweitknopf unter „Preise und Bedingungen“, obwohl der Ticketverkauf zur CfP-Zeit noch nicht läuft.
Vorschlag: während des CfP unter dem Titel ein Kasten mit Frist, zwei Sätzen und Knopf „Beitrag einreichen“; im Status ist Einreichen dann die Hauptaufgabe.

**C3. Kostenfreies Ticket: unklar und im Widerspruch zur Anmeldeseite.** [O]
„Beim Einlösen des Gutscheines wird generell ein normaler Konferenzpreis fällig“ klingt nach vollem Preis; die Anmeldeseite sagt „0 bis Vor-Ort-Preis nach eigener Wahl“ und schließt Lightning Talks und Poster aus, der CfP nicht. Der Satz zu studierenden Vortragenden steht nur hier (offene Frage in `OFFENE-FRAGEN.md`). Kein Link auf `/anmeldung/#Kostenfrei`.
Vorschlag: ein Satz plus Link auf die Anmeldeseite, Ausnahmen vorher klären.

**C4. Fristen stehen ganz am Ende.** [O] [V]
„Termine und Fristen“ ist der letzte Abschnitt, hinter zwei Personenlisten (Handy ab etwa 11.400 px); vergangene Termine sind nicht gekennzeichnet; Fristen für Einreichende, Teilnehmende und Academic Track gemischt.
Vorschlag: Fristen nach oben, Personenlisten ans Ende oder auf die Teamseite verlinken; optional vergangene Termine abgeschwächt (die Fristen sind Daten).

## Mittel

- **C5. Erstvortragende** werden spät angesprochen („Neue Vortragende sind willkommen“ in der Seitenmitte). Es fehlt, wie eine Einreichung aussieht, ob ein pretalx-Konto nötig ist, wann man Bescheid bekommt und was nach der Zusage passiert (siehe „Hinweise für Vortragende“ in `OFFENE-FRAGEN.md`). Vorschlag: „So reichen Sie ein“ in drei Schritten, Hinweis für Neue nach oben. [O]
- **C6. Harte Bedingungen im Fließtext:** Sprache, nur vor Ort, Zustimmung zu Stream und Aufzeichnung, Lizenz CC BY 4.0. Vorschlag: kurze Liste „Das sollten Sie vorher wissen“. [O]
- **C7. Lange Einleitung** (etwa 220 Wörter über Veranstalter, digitale Souveränität, OSM-Samstag und Sprint), bevor es um die Einreichung geht. Vorschlag: zwei, drei Sätze. [O]
- **C8. Einreichungstypen unvollständig:** Länge bei Studi-/Azubi-Session und Poster fehlt; Academic-Track-Begriffe (Peer-Review, single blind, Full Paper) unerklärt. Die Startseite verlinkt während des CfP nur pretalx, nicht diese Seite; wer dort einreicht, sieht die Bedingungen nie. Vorschlag: auf der Startseite zusätzlich „Infos zum Call for Participation“ [V]; Typen als Tabelle (Typ, Dauer, Besonderheit) [O].
- **C9. Voting-Schritte als Aufzählung mit eingetippten Nummern** („- 1\.“): Punkt und Ziffer doppelt, Screenreader sagen keine Reihenfolge an. Linktext „Link zum Community Voting.“. Schreibweisen uneinheitlich („Community Voting“/„Community-Voting“, „Academic Track“/„Academic-Track“). [O]

## Niedrig

- Tippfehler „Worskhops“; `\_single blind\_` erscheint mit Unterstrichen; Bindestrich statt Gedankenstrich in „bewerten - dies“.
- Telefonnummer ohne `tel:`-Link.
- Linktext „PDF“ ohne Inhalt; drei „per E-Mail“-Links mit verschiedenem Betreff.
- Titel „Call for Participation“ und Abschnitt „Call for Participation FOSSGIS 2027 zum Nachlesen“ doppeln sich; „Auf dieser Seite“ hat 11 Einträge.
- In „Bewertungskriterien“ wiederholt der Voting-Punkt die Einleitung, die zwei Sponsorenregeln sagen dasselbe.
- Harte Zeilenumbrüche in der Einleitung statt Absätzen.
- Datumsformat im Status („Donnerstag, 07.01.2027“) anders als in den Fristen („7. Januar 2027“). [V]

## Gut gelöst

Fristen kommen zentral aus `konferenz.yaml`; Einreichungstypen mit fetten Namen und meist mit Dauer; „Auf dieser Seite“ am Desktop und aufklappbar auf dem Handy; gute Zeilenlänge, kein waagerechter Überlauf; der Menüpunkt erscheint nur während des CfP, die Seite bleibt über die Programmseite erreichbar; Bewertungskriterien transparent.

## Gesehen und Einschätzung

Gemessen bzw. gesehen: gleicher Inhalt bei `cfp=offen` und `cfp=zu`, Positionen und Seitenhöhen, Überschriften und Links im HTML, die Tippfehler, der Widerspruch zur Anmeldeseite, die Links der Startseite. Einschätzung: was die Zielgruppen wann suchen, bessere Reihenfolge, Verständlichkeit für Erstvortragende. Mit echten Nutzerinnen und Nutzern ist nichts getestet; Kontrast und Tastatur deckt `make pruefen` ab.

## Antworten des Orgateams (2026-12-20)

- Kostenfreies Ticket: zählen Vorträge und Workshops; ein Preis wird fällig, frei wählbar von 0 bis zum Ticketpreis; studierende Vortragende bekommen einen Gutscheincode für ein kostenfreies Ticket; kein Honorar, auch nicht für Workshops. Eingearbeitet in CfP, Anmeldung und FAQ (C3).
- Academic Track: kurze Erklärung der Begriffe erwünscht; eingearbeitet (C8).
- Keine Einreichungstypen, die nur manchmal vorkommen.
- Aufzeichnung: Standard, aber niemand gegen seinen ausdrücklichen Willen; Beiträge ausschließlich vor Ort. Eingearbeitet (C6).
- pretalx: ohne Konto keine Einreichung; nach der Zusage kommen die Details per E-Mail. Eingearbeitet.
- Namen der Komitees bleiben auf der CfP-Seite; auf die Teamseite kommt nur, wer es ausdrücklich wünscht (Foto ebenso freiwillig).
- Community Voting: nur von `voting_start` bis `voting_ende` zeigen, vorher, soweit bekannt, „startet am …“ (C1, Vorlage).
- Fristen: alle relevanten bleiben auf der Seite (C4).
- Telefonnummer darf öffentlich bleiben; jetzt antippbar.
- Demo-Session, Community-Session und Expert:innenfragestunde zählen beim Ticket nicht; eingearbeitet in CfP, Anmeldung und FAQ.
- Einleitung darf kürzer sein, die Angaben sollen im CfP bleiben: Einleitung auf drei Sätze gekürzt, der Rest steht im neuen Abschnitt „Über die Konferenz“ vor den Komitees, der Satz zum 180-Minuten-Workshop beim Workshop (C7).
- Offen: Länge von Studi-/Azubi-Kurzvortrag und Poster (`OFFENE-FRAGEN.md`).
- Community Voting zeitabhängig umgesetzt (C1, Teil): neuer Shortcode `zeitraum`; vor `voting_start` ein Satz „startet am …“, von `voting_start` bis `voting_ende` der Kasten mit den Schritten, danach nichts. Zum Testen `?heute=` bzw. Datum im Test-Umschalter.
