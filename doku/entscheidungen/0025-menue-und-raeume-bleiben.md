# 0025: Menübenennung bleibt, Räume vorerst nicht als Daten

- **Status:** angenommen, ergänzt durch [0057](0057-unterseiten-ohne-hugo-menues.md) (Unterseiten aus dem Feld `nav`)
- **Datum:** 2026-12-18

## Kontext

Das UX-Review schlug vor dem Redesign zwei weitere Umbauten vor:

- **S3:** Menüpunkte nach dem Gesuchten benennen („Tickets & Anmeldung“, „Anreise & Unterkunft“) und das Team in die Fußzeile verschieben.
- **O3:** Räume und Orte als Daten (`raeume.yaml`), Raumliste mit Ankern und Lageplan, Prüfung gegen den Fahrplan.

## Möglichkeiten

Je Punkt: wie im Kontext vorgeschlagen umbauen, oder beim jetzigen Stand bleiben.

## Entscheidung

- **Menü:** Benennung und Reihenfolge bleiben wie sie sind (Liste `menue` in `data/konferenz.yaml`). [0020](0020-menue-in-allen-phasen-gleich.md) gilt weiter.
- **Räume:** Es gibt noch keine Geodaten aller Gebäude und Räume, und ob es sie geben wird, ist offen. Deshalb vorerst kein eigenes Datenmodell für Räume. Neu entscheiden, sobald solche Daten vorliegen.

## Folgen

- Die Punkte S3 und O3 sind aus „Vor dem Redesign entscheiden“ in `doku/redesign.md` (abgeschlossen, im Git-Verlauf) gestrichen.
- Inhaltliche Fragen zu den Räumen (z. B. fehlende Adressen) bleiben in `doku/OFFENE-FRAGEN.md`.
