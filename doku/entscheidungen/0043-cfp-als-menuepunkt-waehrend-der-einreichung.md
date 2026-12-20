# 0043: Call for Participation als eigener Menüpunkt, genau während der Einreichungszeit

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** löst [0020](0020-menue-in-allen-phasen-gleich.md) teilweise ab (Menü in allen Phasen gleich); nutzt [0056](0056-call-for-participation-als-zustand.md) (Zustand aus den Fristen, [0024](0024-fristen-als-daten.md))

## Kontext

Der Call for Participation ist in den Monaten vor dem Ticketverkauf die wichtigste Aufgabe der Website. Geplant war, ihn als Unterseite von „Programm“ zu zeigen. Während der Einreichungszeit sind „Programm“, „Rahmenprogramm“ und „Anmeldung“ aber meist noch nicht freigeschaltet ([0014](0014-schrittweise-freischalten.md)); als Unterseite ginge er unter oder wäre gar nicht erreichbar. [0020](0020-menue-in-allen-phasen-gleich.md) legt fest, dass das Menü in allen Phasen gleich aussieht.

## Möglichkeiten

1. **Unterseite von „Programm“:** hält 0020 ein, ist aber in der entscheidenden Zeit schwer zu finden.
2. **Immer als Hauptmenüpunkt:** einfach, aber nach der Einreichung ein Menüpunkt ohne Aufgabe.
3. **Hauptmenüpunkt nur während der Einreichung**, gesteuert über die Fristen `cfp_start` und `cfp_ende`.

## Entscheidung

Möglichkeit 3. Der Menüpunkt „Call for Participation“ steht genau von `fristen.cfp_start` bis einschließlich `fristen.cfp_ende` im Menü, als erster Punkt; so lange, wie die Fristen angeben, auch wenn danach Voting oder Academic Track folgen. Auf der Seite selbst steht er immer, damit man sich dort nicht verliert. Ansonsten gilt 0020 weiter: Das Menü ändert sich nicht mit den Phasen.

## Folgen

- Daten: `nur_cfp: true` am Menüeintrag in `data/konferenz.yaml`; Zustand „offen“/„zu“ nach [0056](0056-call-for-participation-als-zustand.md), Code in `layouts/partials/leiste.html`.
- Steht für `cfp_start` oder `cfp_ende` nur der Monat fest, erscheint der Menüpunkt nicht; `make pruefen` warnt dann (Regel `fristen`).
- Die Seite bleibt außerhalb der Einreichungszeit über Links und direkte Adresse erreichbar.
