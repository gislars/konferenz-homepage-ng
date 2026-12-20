# 0059: Reihenfolge der Sponsoren je Stufe, weight freiwillig

- **Status:** angenommen
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0005](0005-eine-datei-pro-sponsor.md) und [0027](0027-sponsorenlogos-nach-stufe.md)

## Kontext

Die Reihenfolge der Sponsoren kam aus `weight:`, einer Zahl über alle Stufen hinweg (Platin 10–20, Gold 30–60, Silber 70–130 …). Die Logos werden aber ohnehin nach Stufe gruppiert; über alle Stufen zählte die Zahl nur beim Blättern auf den Profilseiten. Beim Test mit neuen Orgateam-Mitgliedern war `weight` die häufigste Hürde: Es war unklar, ob die Zahl über alle Stufen zählt, zwischen zwei Stufen war kein Zehnerschritt frei (ein neuer Goldsponsor bekam 65), das Beispiel in der Anleitung war schon vergeben, und für eine freie Zahl mussten alle Dateien durchsucht werden.

## Möglichkeiten

1. **So lassen, besser erklären:** keine Codeänderung, aber Umnummerieren bleibt nötig, sobald eine Stufe voll ist.
2. **`weight` abschaffen, nur nach Namen:** nichts zu pflegen, aber keine bewusste Reihenfolge mehr (die alte Website ordnete nach Zusage).
3. **`weight` freiwillig und nur innerhalb der Stufe:** sortiert wird nach Stufe, dann `weight`, dann Name.

## Entscheidung

Möglichkeit 3. Die Reihenfolge ist überall nach Stufe (Platin zuerst), innerhalb der Stufe nach `weight` (kleinere Zahl zuerst). `weight` ist freiwillig: ohne Zahl oder mit `0` steht ein Sponsor hinter denen mit Zahl, nach Namen. Bei gleicher Zahl entscheidet der Name, die Reihenfolge ist also nie zufällig.

## Folgen

- Code: `layouts/partials/sponsorenliste.html` sortiert nach Stufe, `weight` und Name; alle Stellen (Startseite, Sponsorenseite, Seitenleiste, Fußzeile, Blättern) nutzen diese Liste. Die Tabelle „Ausstellung“ sortiert weiter innerhalb der Stufe nach Namen.
- `make pruefen`: `weight` ist kein Pflichtfeld mehr; die Warnung bei gleicher Zahl entfällt; gemeldet wird nur noch eine Zahl, die keine ganze Zahl ab 0 ist.
- Die vorhandenen Zahlen bleiben gültig, weil sie innerhalb jeder Stufe aufsteigen; neue Sponsoren bekommen die nächste Zehnerzahl ihrer Stufe oder gar keine.
- Anleitung: `AUFGABEN.md` (Sponsor aufnehmen, Sponsor ändern), `REFERENZ.md` (Sponsoren, Reihenfolge), Kommentar in `archetypes/sponsor.md`.
