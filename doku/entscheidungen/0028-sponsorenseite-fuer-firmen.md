# 0028: Sponsorenseite für Firmen: Sponsor werden, Ausstellung, Logos

- **Status:** angenommen, ergänzt durch [0063](0063-sponsorenangaben-global-schalten.md) (Angaben für alle ein- und ausblenden)
- **Datum:** 2026-12-18
- **Ergänzt / löst ab:** ergänzt [0026](0026-veranstalter-prominent.md) (kein eigener Abschnitt für Veranstalter auf der Sponsorenseite)

## Kontext

Seit die Startseite alle Sponsorenlogos nach Stufe zeigt (0027) und die Veranstalter oben nennt (0026), wiederholte die Sponsorenseite fast nur die Startseite. Eigenes hatte sie nur den Link zur Sponsoringbroschüre und die Kontaktadresse. Firmen, die sponsern oder ausstellen wollen, suchen dort aber Pakete, Preise, Fristen und Kontakt; Teilnehmende suchen vor Ort, welche Firma an welchem Stand ist. Die Standnummern standen bisher nur einzeln auf den Profilseiten.

## Möglichkeiten

1. **Seite für Firmen neu ausrichten:** oben „Sponsor werden“ mit Ausstellerstand und Fristen; dann eine Tabelle der Sponsoren und Aussteller; zuletzt die Logowand.
2. **Seite streichen:** „Sponsor werden“ auf die Startseite. Dann fehlt der Ort für Firmen, für die Ausstellungsübersicht und die Übersicht über den Profilseiten.
3. **Nur die Logos staffeln:** schnell, die Doppelung zur Startseite bleibt.

## Entscheidung

Möglichkeit 1. Ein erster Entwurf listete auch die vier Pakete mit Preisen und Leistungen (als Daten in `konferenz.yaml`); das wurde verworfen: Pakete und Preise stehen nur in der Broschüre.

- Die Seite bleibt unter `/sponsoren/` und heißt weiter „Sponsoren“ (Menü unverändert, 0025).
- **Sponsor werden:** Broschüre und Kontakt, Ausstellerstand und eine Liste der Fristen für Sponsoren (`sponsoren_drucksachen`, `stand_anmeldung`).
- **Sponsoren und Aussteller:** Tabelle aller Sponsoren (Platin bis Bronze), immer, auch ohne gebuchten Stand (dann ein Strich); Medienpartner, Veranstalter und Kooperationspartner nur mit `stand:`. Spalten: Aussteller, Stand, Stufe. `make pruefen` warnt bei einem Bronze-Sponsor mit Stand, weil das Bronzepaket laut Broschüre keinen Stand enthält. Sortiert nach Stufe (Platin zuerst, innerhalb der Stufe nach Namen), mit Link zur Profilseite (Shortcode `ausstellung`).
- **Offene Stellen bei Sponsoren und Ausstellern:** eigene Liste nur mit denen, die Stellen eingetragen haben (`jobs:`), nach Namen sortiert (Shortcode `stellen`). Eine Spalte „Stellen“ in der Tabelle wurde verworfen: Leere Zellen und Zahlen nebeneinander laden zum Vergleich ein, und Sponsoren ohne Stellen könnten sich benachteiligt fühlen.
- **Unsere Sponsoren:** dieselbe gestaffelte Logowand wie auf der Startseite (Shortcode `sponsorlogos`).
- Der Abschnitt zu Veranstaltern und Kooperationspartnern entfällt hier; er steht auf der Startseite.
- Der Link „Sponsor werden“ auf der Startseite springt zum Anker `#sponsor-werden`.

## Folgen

- Bei einer neuen Broschüre ändert sich auf der Website nur der Link `links.sponsoring_pdf`.
- Der Text der Seite steht in `content/sponsor/_index.md` und ist wie jede Textseite zu bearbeiten.
- Die alten Vorlagen `verzeichnis.html` und `verzeichnis-logo.html` sind entfernt.
- Wenn sich die Seite nicht bewährt, ist Möglichkeit 2 oder 3 der Rückweg.
