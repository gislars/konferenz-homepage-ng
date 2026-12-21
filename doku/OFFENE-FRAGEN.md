# Offene Fragen

Lose Sammlung von Punkten, die für die Website noch geklärt werden müssen. Ist eine Frage beantwortet, die Antwort an der genannten Stelle eintragen und den Punkt hier löschen. Pfade beziehen sich auf den Jahrgangsordner. Keine persönlichen Daten eintragen ([Regel](LIESMICH.md#so-läuft-eine-änderung)).

## Inhalte, die noch fehlen

- [ ] **FAQ: Kinder mitbringen?** Eltern-Kind-Raum, Wickeln, Betreuung? Entwurf in `content/faq.md`.
- [ ] **FAQ: Fotos und Filmen?** Wer fotografiert, wofür, und wie zeigt man, dass man nicht fotografiert werden möchte? Entwurf in `content/faq.md`.
- [ ] **WLAN:** Netzname und Zugang (z. B. eduroam, Gastnetz)? `content/standort.md#wlan`.
- [ ] **Barrierefreiheit** je Gebäude: stufenloser Zugang, Aufzug, WC, Induktionsschleife, Ruheraum, Plätze, Ansprechperson? `content/standort.md#barrierefreiheit`.
- [ ] **Code of Conduct:** Gibt es einen, wo steht er, wer ist Awareness-Kontakt (Mail, vor Ort, Telefon)? Danach den Satz „schon lange auf der Agenda“ in `content/helfen.md` anpassen.
- [ ] **Allergene:** Wie gekennzeichnet, an wen wendet man sich? Für die FAQ zur Verpflegung.
- [ ] **Räume und Gebäude:** INF 306 („HS4“) und „HS5 (TBA)“ fehlen auf der Website; Wege zwischen den Gebäuden und ein Lageplan auch.
- [ ] **Online-Teilnahme:** Wie kommt man zum Stream, an wen wendet man sich bei Problemen?
- [ ] **Nachlese:** Ab wann sind die Videos online? Gibt es Umfrage, Folien, Fotos, Termin der nächsten Konferenz?
- [ ] **Für Aussteller:** Aufbau- und Anlieferzeiten, Ansprechperson vor Ort?
- [ ] **Weitere Seiten?** Je entscheiden: „Zum ersten Mal dabei?“, Hinweise für Vortragende, Presse, Kanäle (Mastodon, RSS, Newsletter), englische Kurzseite.
- [ ] **Datenschutzerklärung:** Es fehlen uMap, pretalx, das Video von files.fossgis.de, die Beta auf GitHub Pages und `localStorage` für hell/dunkel; „keine IP-Adressen“ prüfen. Orga oder Vorstand.

## Fragen zu vorhandenen Texten

- [ ] **Matrix-Raum:** Die FAQ nannte unter „Kontakt zum Konferenzorgateam“ `#FOSSGIS2027`, verlinkte aber `#fossgis_helfen`. Vorläufig verlinken FAQ und Anmeldung `links.matrix` (Orga-Raum), Helfen und FAQ zusätzlich `links.helferchat`. Stimmt das? (mit dem Team klären)
- [ ] **Ermäßigung für Arbeitslose:** Die Website nennt beim ermäßigten Ticket auch Arbeitslose, der Ticketshop nicht (nur Schüler:innen, Azubis, Freiwilligendienstleistende, Studierende, Rentner:innen). Was gilt?
- [ ] **Teilnahmebescheinigung:** Die FAQ sagt „auf Anfrage“ und zugleich „über den Bestelllink“. Muss man sie anfragen?
- [ ] **Öffnungszeit 9–18 Uhr:** Nur Garderobe oder ganzer Welcome Desk?
- [ ] **Stornierung:** Bis 14 Tage vorher (23.02.) oder bis zum Versand der Teilnahmeinfos (04.03.)? FAQ nennt beides, AGB nichts.
- [ ] **AGB, Streitbeilegung:** Die EU-Plattform ist wohl seit Juli 2025 eingestellt. Absatz in `content/agb.md` streichen? Vorstand oder juristisch prüfen.
- [ ] **Bildungszeit:** Thüringen und Sachsen-Anhalt standen unter „Anerkennung“ und „im Antragsverfahren“; vorläufig nur anerkannt. Gilt der Bescheid Sachsen-Anhalt von 2024 auch 2027? Welchen Stand hat Hamburg (stand in keiner Liste)?
- [ ] **CfP-Formate:** Wie lang ist ein Vortrag in der Studi- und Azubi-Session? Gibt es eine Länge für Abstracts? Bekommen Azubis ein Ticket wie Studierende? (`data/formate.yaml`)
- [ ] **Helfen:** Auf `content/helfen.md` fehlen Termine für Schulung und Infotreffen.
- [ ] **Begriffe:** Welches Wort für den Ticketshop? Heute sechs verschiedene:
  - „Ticketshop“: `content/anmeldung/_index.md` (mehrfach), `content/rahmenprogramm/exkursionen.md`, `content/bausteine/gutschein-einloesen.md`, `layouts/shortcodes/ticketshop.html`
  - „Bestellsystem“: `content/faq.md` (2×), `content/anmeldung/_index.md`, `layouts/index.html`
  - „Anmeldesystem“: `content/agb.md`, `data/rahmenprogramm.yaml` (OSM-Samstag, Community Sprint)
  - „Buchungssystem“: `content/faq.md` (Online-Plattform)
  - „Ticketbuchung“: `content/faq.md` (Workshops), `data/rahmenprogramm.yaml`
  - „Ticketsystem“: `content/helfen.md` (Bildungszeit)
- [ ] **Fristen:** Bitte `fristen:` in `data/konferenz.yaml` einmal durchsehen; fehlt eine?

## Apps-Seite (`content/programm/apps.md`)

- [ ] **Sichtbarkeit:** Nur aus der FAQ verlinkt. Versteckt lassen oder auf der Programmseite verlinken?
- [ ] **Bilder:** „Hier ein paar Ansichten …“ steht ohne Bilder. Screenshots ergänzen oder Satz streichen?
- [ ] **Erklärvideo:** Von 2026, ohne Untertitel. Neues Video, Untertitel oder Textfassung?

## Gestaltung und Sponsoren

- [ ] **Jobbörse:** Gibt es 2027 wieder eine? Bis dahin bleibt `content/jobboerse.md` ausgeblendet.
- [ ] **Logogrößen nach Stufe:** Passt die Staffelung (ADR 0027)? Platin-Logos auf dem Handy auch auf Unterseiten?
- [ ] **Platin in der Seitenleiste:** Dauerhaft exklusive Leistung des Platinpakets (dann in der Broschüre nennen)? Vereinsintern klären (ADR 0030).
- [ ] **Kacheln ohne Profilseite:** Externe Ziele (Veranstalter, Medienpartner) kennzeichnen oder für alle eine Profilseite?
- [ ] **Standplan:** Kommt ein echter Plan? Sonst das Beispielbild aus `content/sponsor/_index.md` entfernen.
- [ ] **Nummern vor den Sponsorenlogos** (z. B. `204-gbd.png`): Ist die erste Ziffer die Sponsorkategorie, warum wurde das eingeführt, und braucht es noch jemand? Die neue Website nutzt die Nummern nicht.
- [ ] **Dienstleisterliste:** Dürfen die Open-Source-Projekte der Sponsoren daraus auf den Profilseiten stehen? Mit wem abstimmen? Bis dahin bleibt alles auf `aktiv: false`.

## Handy und Barrierefreiheit

- [ ] **Echte Geräte:** Auf dem iPhone und mit Screenreader (TalkBack, VoiceOver) ist noch nichts getestet (ADR 0029).

## Vor dem Veröffentlichen

- [ ] **robots.txt:** Wer den Webserver betreut: `robots.txt` mit `Sitemap: https://fossgis-konferenz.de/2027/sitemap.xml` anlegen (fehlt, Stand 2026-12-20).
