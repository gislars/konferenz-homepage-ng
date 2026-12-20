# 0050: Fremde Dienste nur geprüft und erst nach Zutun der Besuchenden

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam

## Kontext

Eingebettete Karten (uMap) luden beim Seitenaufruf Inhalte von fremden Servern, mit Freigabe für den Standort. Dabei werden Daten der Besuchenden an Dritte übertragen, ohne dass sie es wollten. Welche fremden Dienste die Website lädt, war nirgends festgehalten; jeder neue Dienst muss in die Datenschutzerklärung.

## Möglichkeiten

1. **So lassen:** bequem, aber Übertragung ohne Zutun.
2. **Keine Karten einbetten, nur verlinken:** datensparsam, aber weniger hilfreich.
3. **Karte erst nach Klick laden,** daneben immer ein normaler Link; dazu eine Liste erlaubter fremder Dienste, die `make pruefen` durchsetzt.

## Entscheidung

Möglichkeit 3, als ein Grundsatz: Fremde Dienste werden nur eingebunden, wenn sie geprüft und freigegeben sind, und laden erst, wenn die Besuchenden es wollen.

- Freigegeben sind nur die Dienste auf der Liste in `werkzeug/pruefen.py` (`FREMDE_HOSTS`). Neue Dienste nur nach Rücksprache mit Orgateam und Vorstand und mit Eintrag in der Datenschutzerklärung.
- Wo es ohne den Dienst geht, lädt er erst nach Klick: Karten nach „Karte hier anzeigen“, ohne Freigabe für den Standort; der Link zur Karte steht immer daneben.

## Folgen

- Code: Shortcode `karte`, Laden im Browser in `layouts/partials/phase-links.html`; ohne JavaScript bleibt nur der Link ([0041](0041-ohne-javascript-nutzbar.md)).
- `make pruefen` meldet jeden fremden Dienst, der nicht auf der Liste steht.
- Fahrplan- und Ticket-Widget laden weiter direkt, weil die Seite ohne sie ihren Zweck nicht erfüllt ([0013](0013-pretalx-widget-unveraendert.md), Ausnahme in [0041](0041-ohne-javascript-nutzbar.md)); beide Dienste stehen auf der Liste.
- Die Datenschutzerklärung nennt noch nicht alle Dienste der Liste (offen, `2027/OFFENE-FRAGEN.md`).
