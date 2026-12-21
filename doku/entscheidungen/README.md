# Entscheidungen

Hier steht, **was** für die Konferenz-Website entschieden wurde und **warum**. Jede Entscheidung ist eine kurze Datei (ein „Architecture Decision Record“, kurz ADR). Die Anleitung für die tägliche Pflege ist `2027/LIESMICH.md` (Nachschlagen: `2027/REFERENZ.md`, Betrieb: `doku/betrieb.md`, Entwicklung: `CONTRIBUTING.md`); hier steht der Hintergrund dazu.

Die Entscheidungen gelten für alle Jahrgänge (`2027`, `2028`, …), solange keine neuere sie ablöst.

## Eine Entscheidung festhalten

1. `0000-vorlage.md` kopieren, nächste freie Nummer vergeben, Titel klein mit Bindestrichen: `NNNN-titel-der-entscheidung.md`. Nummern, die schon auf einem anderen Branch vergeben sind, stehen unten als „reserviert“ und werden übersprungen.
2. Kontext, Möglichkeiten, Entscheidung und Folgen kurz ausfüllen, eine Entscheidung je Datei. Ist noch nichts entschieden, Status `vorgeschlagen`.
3. In die Liste unten eintragen.

Eine angenommene Entscheidung wird nicht umgeschrieben. Ändert sich etwas, entsteht eine neue Datei; bei der alten wird der Status gesetzt:

- „abgelöst durch NNNN“, wenn sie nicht mehr gilt,
- „teilweise abgelöst durch NNNN (Punkt …)“, wenn nur einzelne Punkte nicht mehr gelten,
- „ergänzt durch NNNN“, wenn sie weiter gilt und die neue etwas hinzufügt.

Die neue Datei nennt die alte in der Zeile „Ergänzt / löst ab“. Erlaubt sind an angenommenen Entscheidungen nur die Statuszeile und redaktionelle Korrekturen (Links, Pfade, Tippfehler), keine Nachträge mit neuen Festlegungen. Als Entscheider steht eine Rolle, nie ein Name; keine persönlichen Daten, nur Platzhalter (wie in der LIESMICH). Einzelheiten: [0035](0035-regeln-fuer-entscheidungen.md).

Was erst mit dem Redesign entschieden wird, steht in [`doku/redesign.md`](../redesign.md).

## Übersicht

| Nr. | Entscheidung | Status |
|---|---|---|
| [0001](0001-entscheidungen-als-adr.md) | Entscheidungen als ADRs festhalten | angenommen, ergänzt durch 0035 |
| [0002](0002-statische-website-mit-hugo.md) | Statische Website mit Hugo statt PHP, live ab 2028 | angenommen |
| [0003](0003-ein-ordner-pro-jahrgang.md) | Ein Ordner pro Jahrgang | angenommen |
| [0004](0004-eckdaten-nur-an-einer-stelle.md) | Eckdaten nur an einer Stelle | angenommen, teilweise abgelöst durch 0044 |
| [0005](0005-eine-datei-pro-sponsor.md) | Eine Datei pro Sponsor mit vorausgefüllten Feldern | angenommen, ergänzt durch 0059 |
| [0006](0006-zeitabhaengiges-im-browser.md) | Zeitabhängige Teile im Browser umschalten | angenommen, ergänzt durch 0021, 0023, 0056, 0060, teilweise abgelöst durch 0046 |
| [0007](0007-entwuerfe-und-verborgene-eintraege.md) | Entwürfe und nicht gezeigte Einträge | angenommen |
| [0008](0008-automatik-schlaegt-vor.md) | Automatik schlägt vor, freigeschaltet wird von Hand | angenommen, ergänzt durch 0064 |
| [0009](0009-regeln-als-pruefung.md) | Regeln werden von make pruefen durchgesetzt | angenommen |
| [0010](0010-keine-personendaten-in-doku-und-code.md) | Keine persönlichen Daten in Doku und Code | angenommen |
| [0011](0011-feste-hugo-version.md) | Feste Hugo-Version pro Jahrgang | angenommen |
| [0012](0012-oeffentliche-beta-vorschau.md) | Öffentliche Beta-Vorschau auf GitHub Pages | angenommen, ergänzt durch 0039, 0046 |
| [0013](0013-pretalx-widget-unveraendert.md) | pretalx-Widget bleibt unverändert | angenommen |
| [0014](0014-schrittweise-freischalten.md) | Menüpunkte und Seiten werden schrittweise nach Planungsstand freigeschaltet | angenommen, ergänzt durch 0057 |
| [0015](0015-veroeffentlichen-von-hand.md) | Veröffentlichen von Hand, ohne Zeitsteuerung | angenommen, ergänzt durch 0023 |
| [0016](0016-konferenzdaten-ohne-darstellung.md) | Konferenzdaten beschreiben Inhalt, nicht Darstellung | angenommen, ergänzt durch 0053 |
| [0017](0017-aufklappbare-eintraege-per-shortcode.md) | Aufklappbare Einträge per Shortcode `frage` | angenommen |
| [0018](0018-keine-gliederung-nach-vermutung.md) | Keine Gliederung nach Vermutung: Termine nur aus dem Rahmenprogramm | angenommen |
| [0019](0019-schema-und-aufteilung-der-konferenzdaten.md) | Schema für konferenz.yaml, feste Adressen in hugo.toml, Jobbörse als Datei | angenommen, teilweise abgelöst durch 0057 |
| [0020](0020-menue-in-allen-phasen-gleich.md) | Das Menü sieht in allen Phasen gleich aus | angenommen, ergänzt durch 0023, teilweise abgelöst durch 0043 |
| [0021](0021-folgen-aus-dem-layout-review.md) | Sofort-Änderungen aus dem Layout-Review | angenommen |
| [0022](0022-links-ohne-neuen-tab.md) | Links öffnen keinen neuen Tab | angenommen |
| [0023](0023-phase-konferenzwoche.md) | Eigene Phase für die Konferenzwoche | angenommen, ergänzt durch 0046, 0056 |
| [0024](0024-fristen-als-daten.md) | Fristen als Daten in konferenz.yaml | angenommen, ergänzt durch 0037, 0056 |
| [0025](0025-menue-und-raeume-bleiben.md) | Menübenennung bleibt, Räume vorerst nicht als Daten | angenommen, ergänzt durch 0057 |
| [0026](0026-veranstalter-prominent.md) | Veranstalter und Kooperationspartner oben auf der Startseite | angenommen, ergänzt durch 0028 |
| [0027](0027-sponsorenlogos-nach-stufe.md) | Sponsorenlogos auf der Startseite ohne Namen, Größe nach Stufe | angenommen, ergänzt durch 0059 |
| [0028](0028-sponsorenseite-fuer-firmen.md) | Sponsorenseite für Firmen: Sponsor werden, Ausstellung, Logos | angenommen, ergänzt durch 0063 |
| [0029](0029-handy-kopfzeile-und-menue.md) | Auf dem Handy schmale Kopfzeile mit Knopf „Menü“, Seitenleiste nach dem Inhalt | angenommen, ergänzt durch 0036, 0052, 0055, teilweise abgelöst durch 0031, 0054 |
| [0030](0030-seitenleiste-desktop.md) | Seitenleiste am Desktop: Abschnitte im Menü, Ticketstatus darunter, Werbezone unten | angenommen, teilweise abgelöst durch 0055 |
| [0031](0031-mitlaufende-kopfzeile-auf-dem-handy.md) | Auf dem Handy bleibt die Kopfzeile im Hochformat oben stehen | angenommen, löst 0029 teilweise ab |
| 0032 | Eigene Handy-Schriftskala | verworfen, keine Datei (`doku/redesign.md`) |
| [0033](0033-anleitung-in-drei-dateien.md) | Doku nach Zielgruppe: README, LIESMICH, Aufgaben, Referenz, Betrieb, CONTRIBUTING | angenommen |
| [0034](0034-open-source-engagement-aus-dienstleisterliste.md) | Open-Source-Engagement der Sponsoren per Abgleich mit der Dienstleisterliste | angenommen, teilweise abgelöst durch 0064 |
| [0035](0035-regeln-fuer-entscheidungen.md) | Regeln für Status, Änderungen und Umfang der Entscheidungen | angenommen |
| [0036](0036-kein-ticketknopf-in-der-handy-kopfzeile.md) | Kein Ticketknopf in der Kopfzeile auf dem Handy | angenommen |
| [0037](0037-stornofrist-berechnet.md) | Stornofrist wird berechnet und ist als Frist nutzbar | angenommen |
| [0038](0038-keine-jetzt-ansicht-kein-offline-modus.md) | Keine eigene Jetzt-Ansicht und kein Offline-Modus | angenommen |
| [0039](0039-vorschau-fuer-fremde-pull-requests-nur-mit-label.md) | Vorschau für Pull Requests von außen erst nach Label | angenommen |
| [0040](0040-deutsche-bezeichner.md) | Deutsche Namen für Dateien, Felder und Befehle | angenommen |
| [0041](0041-ohne-javascript-nutzbar.md) | Jede Seite ist ohne JavaScript nutzbar | angenommen |
| [0042](0042-make-python-und-chromium.md) | make als Bedienung, Python und Chromium für die Werkzeuge | angenommen |
| [0043](0043-cfp-als-menuepunkt-waehrend-der-einreichung.md) | Call for Participation als Menüpunkt während der Einreichungszeit | angenommen, löst 0020 teilweise ab |
| [0044](0044-jede-angabe-nur-einmal-pflegen.md) | Jede Angabe nur an einer Stelle pflegen, mehrfach anzeigen erlaubt | angenommen, löst 0004 teilweise ab, ergänzt durch 0045, 0048, 0061 |
| [0045](0045-website-fuehrt-beim-cfp.md) | Website führt beim Call for Participation, pretalx bekommt eine Kopie | angenommen, ergänzt 0044, teilweise abgelöst durch 0058 |
| [0046](0046-testparameter-nur-lokal-und-in-der-beta.md) | Testparameter und Test-Umschalter nur lokal und in der Beta | angenommen, löst 0006 teilweise ab, ergänzt 0012, 0023 |
| [0047](0047-dunkelmodus.md) | Dunkelmodus folgt dem Gerät, mit Umschalter | angenommen |
| [0048](0048-kalender-abo-fuer-das-rahmenprogramm.md) | Kalenderdatei zum Abonnieren für das Rahmenprogramm | angenommen, ergänzt 0044 |
| [0049](0049-web-manifest-je-jahrgang.md) | Web-Manifest je Jahrgang mit quadratischem Logo | angenommen |
| [0050](0050-fremde-inhalte-erst-nach-klick.md) | Fremde Dienste nur geprüft und erst nach Zutun | angenommen |
| [0051](0051-schriftgroessen-in-rem.md) | Schriftgrößen in rem mit festem Verhältnis | angenommen |
| [0052](0052-umbruchpunkte-in-em.md) | Umbruchpunkte des Layouts in em | angenommen, ergänzt 0029, 0051 |
| [0053](0053-konferenzwoche-mit-datum-und-art.md) | Tage der Konferenzwoche mit Datum und Art | angenommen, ergänzt 0016 |
| [0054](0054-menueknopf-mit-symbol.md) | Menüknopf auf dem Handy mit drei Strichen ohne sichtbare Beschriftung | angenommen, löst 0029 teilweise ab |
| [0055](0055-abschnitte-im-handy-menue.md) | Offenes Menü auf dem Handy zeigt die Abschnitte der Seite | angenommen, löst 0030 teilweise ab |
| [0056](0056-call-for-participation-als-zustand.md) | Call for Participation als eigener Zustand neben den Phasen | angenommen, ergänzt 0006, 0023, 0024 |
| [0057](0057-unterseiten-ohne-hugo-menues.md) | Unterseiten aus dem Feld nav, ohne Hugo-Menüs | angenommen, löst 0019 teilweise ab |
| [0058](0058-bauen-und-pruefen-ohne-internet.md) | Bauen und Prüfen ohne Internet, Abfragen bei fremden Diensten nur auf ausdrücklichen Aufruf | angenommen, löst 0045 teilweise ab, ergänzt durch 0064, 0065 |
| [0059](0059-sponsorenreihenfolge-je-stufe.md) | Reihenfolge der Sponsoren je Stufe, weight freiwillig | angenommen, ergänzt 0005, 0027 |
| [0060](0060-hinweise-nach-phase.md) | Hinweise in der Seitenleiste auch nach Phase | angenommen, ergänzt 0006 |
| [0061](0061-bildungszeit-als-daten.md) | Bildungszeit als Daten je Bundesland | angenommen, ergänzt 0044 |
| [0062](0062-befehle-fuer-die-haeufigsten-aufgaben.md) | Befehle für die häufigsten Aufgaben | angenommen |
| [0063](0063-sponsorenangaben-global-schalten.md) | Angaben der Sponsoren für alle auf einmal ein- und ausblenden | angenommen, ergänzt 0014, 0028 |
| [0064](0064-abgeholte-angaben-in-der-sponsordatei.md) | Angaben aus pretalx und der Dienstleisterliste in der Sponsordatei, mit Kennzeichen | angenommen, löst 0034 teilweise ab, ergänzt 0008, 0058, ergänzt durch 0065 |
| [0065](0065-zwischenspeicher-fuer-downloads.md) | Zwischenspeicher für heruntergeladene Daten, bis zum Löschen | angenommen, ergänzt 0058, 0064 |
