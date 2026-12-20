# 0046: Testparameter und Test-Umschalter gibt es nur lokal und in der Beta-Vorschau

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** löst [0006](0006-zeitabhaengiges-im-browser.md) teilweise ab (Punkt: `?phase=` zum Testen gilt nicht mehr auf der echten Website); ergänzt [0023](0023-phase-konferenzwoche.md) (`?phase=woche`) und [0012](0012-oeffentliche-beta-vorschau.md) (Beta-Vorschau)

## Kontext

Phasen, Call for Participation und Fristen schalten im Browser um ([0006](0006-zeitabhaengiges-im-browser.md)). Zum Ansehen anderer Zustände gibt es die URL-Parameter `?phase=`, `?cfp=` und `?heute=` sowie einen Test-Umschalter. Auf der echten Website könnte jeder damit falsche Zustände erzeugen und als Link weitergeben, etwa einen scheinbar offenen Ticketverkauf. Das darf nicht möglich sein, und es muss nachweisbar sein.

## Möglichkeiten

1. **Parameter überall auswerten:** bequem zum Testen, auf der echten Website nicht hinnehmbar.
2. **Auf der echten Website per Script abschalten:** der Code stünde weiter im HTML; ein Fehler im Script würde sie wieder öffnen.
3. **Code nur beim Bau für lokal und Beta erzeugen,** auf der echten Website fehlt er ganz; eine Prüfung weist das bei jedem Lauf nach.

## Entscheidung

Möglichkeit 3. Testparameter und Test-Umschalter stehen nur im HTML, wenn lokal (`hugo server`, also `make vorschau`) oder für die Beta-Vorschau (Umgebung `vorschau`) gebaut wird. Auf der echten Website fehlt der Code ganz.

## Folgen

- Die Bedingung steht an einer Stelle: `layouts/partials/testmodus.html`. Neuer Testcode wird nur mit `if partial "testmodus.html" .` ausgegeben.
- `make bauen` baut ausdrücklich mit der Umgebung `production`, unabhängig von `HUGO_ENVIRONMENT`.
- `make pruefen` baut wie die echte Website und meldet einen Fehler (Regel `testmodus`), sobald eine Seite URL-Parameter auswertet oder den Test-Umschalter enthält.
