# 0026: Veranstalter und Kooperationspartner oben auf der Startseite

- **Status:** angenommen, ergänzt durch [0028](0028-sponsorenseite-fuer-firmen.md) (Sponsorenseite; `verzeichnis.html` entfernt)
- **Datum:** 2026-12-18

## Kontext

Auf der Hugo-Startseite standen die Veranstalter ganz unten nach den Sponsoren, in einem Abschnitt mit fünf Logos unter der Stufe „Veranstalter“. Die PHP-Seiten 2026 und 2027 nennen sie dagegen direkt nach der Begrüßung: ein Satz, darunter große Logos in zwei Reihen (FOSSGIS e.V., OpenStreetMap, OSGeo; darunter Universität und Partner vor Ort).

Vorgaben des Orgateams: Die Veranstalter treiben die Umsetzung der Konferenz und sollen prominent genannt werden. FOSSGIS e.V., OpenStreetMap und OSGeo sind eine Gruppe, denn der FOSSGIS e.V. ist zugleich deutsches Chapter von OpenStreetMap und OSGeo. Universität und Institute arbeiten eng mit dem FOSSGIS e.V. zusammen und sollen ebenfalls prominent erscheinen.

## Möglichkeiten

1. **Oben, mit großen Logos:** Abschnitt direkt nach der Einleitung, eine Reihe je Gruppe.
2. **Zusätzlich eine Zeile auf jeder Seite:** „Eine Konferenz des / FOSSGIS e.V. (OpenStreetMap und OSGeo in Deutschland)“.
3. **Logoleiste unter dem Foto:** sehr prominent, aber Logos klein und ohne Einordnung.
4. **Wie in der PHP-Fassung:** große Logos; auf dem Handy mehrere Bildschirmhöhen vor Terminen und Tickets.
5. **Fußzeile oder unten nach den Sponsoren:** wird der Rolle der Veranstalter nicht gerecht.

## Entscheidung

Möglichkeiten 1 und 2.

- Neue Stufe `Kooperation` in `content/sponsor/*.md` für Universität, Institute und Partner vor Ort. `Veranstalter` bleibt für FOSSGIS e.V., OpenStreetMap und OSGeo.
- Startseite: Abschnitt „Wer die Konferenz ausrichtet“ direkt nach der Einleitung, vor der Konferenzwoche, mit dem Satz `veranstalter`. Darunter große Logos ohne Namen und ohne Zeilenkopf: erste Reihe Veranstalter, zweite Reihe Kooperationspartner (Name im Alternativtext). Auf dem Handy kleiner, damit der Block nicht mehrere Bildschirmhöhen füllt. Die Sponsoren folgen weiter unten.
- Sponsorenseite: kein eigener Abschnitt, weil er auf der Startseite steht (siehe [0028](0028-sponsorenseite-fuer-firmen.md)).
- Fußzeile jeder Seite: erste Zeile „Eine Konferenz des“, zweite Zeile `veranstalter_kurz` aus `data/konferenz.yaml`, dahinter automatisch „in Kooperation mit …“ mit allen Kooperationspartnern aus `content/sponsor/` (nach `weight`, verlinkt auf ihre Website). Bei sehr vielen Partnern (etwa ab zehn) würde die Zeile zu lang; das ist derzeit nicht absehbar.

## Folgen

- Kooperationspartner bekommen wie Veranstalter keine Vortragsvorschläge von `make fahrplan`.
- Größe und Gestaltung der Logos legt das Redesign fest; die Reihenfolge (Veranstalter vor Sponsoren, direkt nach der Einleitung) bleibt.
- Umsetzung: `layouts/index.html`, `layouts/partials/logoband.html`, `layouts/_default/sponsoren.html`, `layouts/partials/verzeichnis.html`, `layouts/partials/fuss.html`.
