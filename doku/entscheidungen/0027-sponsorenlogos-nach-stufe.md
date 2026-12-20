# 0027: Sponsorenlogos auf der Startseite ohne Namen, Größe nach Stufe

- **Status:** angenommen, ergänzt durch [0059](0059-sponsorenreihenfolge-je-stufe.md)
- **Datum:** 2026-12-18
- **Überprüfen bei:** Antwort der Orga zu Logogröße je Stufe (`OFFENE-FRAGEN.md`)

## Kontext

Auf der Startseite waren alle Sponsorenlogos gleich groß (64 px hoch) und hatten den Namen als Text darunter; die Stufe stand nur als kleine Beschriftung. Die Sponsoringbroschüre verspricht je Stufe eine andere Sichtbarkeit auf der Website: Platin „prominente“, Gold „große“, Silber „mittelgroße“ Logoplatzierung, Bronze ein „kleines Logo“. Die bisherige Website setzt das mit Höchstmaßen je Logo um: Platin 390×195, Gold 350×155, Silber 220×110, Bronze und Medienpartner 150×75 px.

## Möglichkeiten

1. **Startseite ohne Namen, Größe nach Stufe; Sponsorenseite mit Namen:** Die Startseite zeigt, wer die Konferenz unterstützt; auf der Sponsorenseite sucht man eine Firma (auch mit der Browsersuche, die Alternativtexte nicht findet).
2. **Überall ohne Namen:** einheitlich, aber Firmen sind auf der Sponsorenseite schwerer zu finden, und Bildmarken ohne Schriftzug sind nicht zu erkennen.
3. **Wie bisher:** gleich große Logos mit Namen; erfüllt die Staffelung der Broschüre nicht.

## Entscheidung

Möglichkeit 1.

- Startseite: je Stufe eine Gruppe mit kleiner Überschrift (`h3`: Platin, Gold, Silber, Bronze, Medienpartner), Logos ohne Namen. Der Name steht im Alternativtext.
- Höchstmaße je Logo in den Verhältnissen der bisherigen Website, angepasst an die schmalere Inhaltsspalte: Platin 270×135, Gold 240×110, Silber 160×80, Bronze und Medienpartner 120×60 px; auf dem Handy Platin über die ganze Breite (100 px hoch), Gold 145×75, Silber 95×50, Bronze und Medienpartner 70×40 px.
- Sponsorenseite: dieselbe gestaffelte Logowand ohne Namen; die Namen stehen dort in der Liste der Firmenausstellung ([0028](0028-sponsorenseite-fuer-firmen.md)).

## Folgen

- Gilt vorläufig, bis die Orga die Frage nach Logogröße und Platzierung je Stufe beantwortet (`OFFENE-FRAGEN.md`); dann nur die Maße in `assets/css/site.css` (`.sponsorlogos--…`) ändern.
- Umsetzung: `layouts/partials/sponsorlogos.html`, `layouts/index.html`, Shortcode `sponsorlogos` für die Sponsorenseite.
