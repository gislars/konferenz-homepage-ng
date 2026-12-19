# Entscheidungen

Hier steht, **was** für die Konferenz-Website entschieden wurde und **warum**. Jede Entscheidung ist eine kurze Datei (ein „Architecture Decision Record“, kurz ADR). Die Anleitung für die tägliche Pflege bleibt `2027/LIESMICH.md`; hier steht der Hintergrund dazu.

Die Entscheidungen gelten für alle Jahrgänge (`2027`, `2028`, …), solange keine neuere sie ablöst.

## Eine Entscheidung festhalten

1. `0000-vorlage.md` kopieren, nächste freie Nummer vergeben, Titel klein mit Bindestrichen: `0029-titel-der-entscheidung.md`.
2. Kontext, Möglichkeiten, Entscheidung und Folgen kurz ausfüllen. Ist noch nichts entschieden, Status `vorgeschlagen`.
3. In die Liste unten eintragen.

Eine angenommene Entscheidung wird nicht umgeschrieben. Ändert sich etwas, entsteht eine neue Datei; bei der alten wird der Status auf „abgelöst durch NNNN“ gesetzt. Keine persönlichen Daten, nur Platzhalter (wie in der LIESMICH).

## Übersicht

| Nr. | Entscheidung | Status |
|---|---|---|
| [0001](0001-entscheidungen-als-adr.md) | Entscheidungen als ADRs festhalten | angenommen |
| [0002](0002-statische-website-mit-hugo.md) | Statische Website mit Hugo statt PHP, live ab 2028 | angenommen |
| [0003](0003-ein-ordner-pro-jahrgang.md) | Ein Ordner pro Jahrgang | angenommen |
| [0004](0004-eckdaten-nur-an-einer-stelle.md) | Eckdaten nur an einer Stelle | angenommen |
| [0005](0005-eine-datei-pro-sponsor.md) | Eine Datei pro Sponsor mit vorausgefüllten Feldern | angenommen |
| [0006](0006-zeitabhaengiges-im-browser.md) | Zeitabhängige Teile im Browser umschalten | angenommen, ergänzt durch 0023 |
| [0007](0007-entwuerfe-und-verborgene-eintraege.md) | Entwürfe und nicht gezeigte Einträge | angenommen |
| [0008](0008-automatik-schlaegt-vor.md) | Automatik schlägt vor, freigeschaltet wird von Hand | angenommen |
| [0009](0009-regeln-als-pruefung.md) | Regeln werden von `make pruefen` durchgesetzt | angenommen |
| [0010](0010-keine-personendaten-in-doku-und-code.md) | Keine persönlichen Daten in Doku und Code | angenommen |
| [0011](0011-feste-hugo-version.md) | Feste Hugo-Version pro Jahrgang | angenommen |
| [0012](0012-oeffentliche-beta-vorschau.md) | Öffentliche Beta-Vorschau auf GitHub Pages | angenommen |
| [0013](0013-pretalx-widget-unveraendert.md) | pretalx-Widget bleibt unverändert | angenommen |
| [0014](0014-schrittweise-freischalten.md) | Menüpunkte und Seiten schrittweise nach Planungsstand freischalten | angenommen |
| [0015](0015-veroeffentlichen-von-hand.md) | Veröffentlichen von Hand, ohne Zeitsteuerung | angenommen |
| [0016](0016-konferenzdaten-ohne-darstellung.md) | Konferenzdaten beschreiben Inhalt, nicht Darstellung | angenommen |
| [0017](0017-aufklappbare-eintraege-per-shortcode.md) | Aufklappbare Einträge per Shortcode `frage` | angenommen |
| [0018](0018-keine-gliederung-nach-vermutung.md) | Keine Gliederung nach Vermutung: Termine nur aus dem Rahmenprogramm | angenommen |
| [0019](0019-schema-und-aufteilung-der-konferenzdaten.md) | Schema für konferenz.yaml, feste Adressen in hugo.toml, Jobbörse als Datei | angenommen |
| [0020](0020-menue-in-allen-phasen-gleich.md) | Das Menü sieht in allen Phasen gleich aus | angenommen |
| [0021](0021-folgen-aus-dem-layout-review.md) | Sofort-Änderungen aus dem Layout-Review | angenommen |
| [0022](0022-links-ohne-neuen-tab.md) | Links öffnen keinen neuen Tab | angenommen |
| [0023](0023-phase-konferenzwoche.md) | Eigene Phase für die Konferenzwoche | angenommen |
| [0024](0024-fristen-als-daten.md) | Fristen als Daten in konferenz.yaml | angenommen |
| [0025](0025-menue-und-raeume-bleiben.md) | Menübenennung bleibt, Räume vorerst nicht als Daten | angenommen |
| [0026](0026-veranstalter-prominent.md) | Veranstalter und Kooperationspartner oben auf der Startseite | angenommen |
| [0027](0027-sponsorenlogos-nach-stufe.md) | Sponsorenlogos auf der Startseite ohne Namen, Größe nach Stufe | angenommen |
| [0028](0028-sponsorenseite-fuer-firmen.md) | Sponsorenseite für Firmen: Sponsor werden, Ausstellung, Logos | angenommen |
| [0029](0029-handy-kopfzeile-und-menue.md) | Auf dem Handy schmale Kopfzeile mit Knopf „Menü“, Seitenleiste nach dem Inhalt | angenommen |
| [0030](0030-seitenleiste-desktop.md) | Seitenleiste am Desktop: Abschnitte im Menü, Ticketstatus darunter, Werbezone unten | angenommen |
