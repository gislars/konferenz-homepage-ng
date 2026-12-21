# 0023: Eigene Phase für die Konferenzwoche

- **Status:** angenommen, ergänzt durch [0046](0046-testparameter-nur-lokal-und-in-der-beta.md) (Testparameter nur lokal und in der Beta) und [0056](0056-call-for-participation-als-zustand.md) (Zustand Call for Participation)
- **Datum:** 2026-12-18
- **Ergänzt / löst ab:** ergänzt [0006](0006-zeitabhaengiges-im-browser.md), [0015](0015-veroeffentlichen-von-hand.md) und [0020](0020-menue-in-allen-phasen-gleich.md) (vierte Phase `woche`)

## Kontext

Bisher kannte die Website drei Phasen ([0006](0006-zeitabhaengiges-im-browser.md)): `vor`, `shop` (bis einschließlich `konferenz_ende`) und `nach`. Während der Konferenz zeigte sie deshalb weiter „Ticketshop offen – Jetzt anmelden“, obwohl dann Fahrplan, Anreise und Räume gesucht werden (UX-Review, Befund S1). Ohne eigene Phase lässt sich auch nicht umsetzen, dass die Startseite die Aufgabe der Phase hervorhebt (`doku/redesign.md` (abgeschlossen, im Git-Verlauf)).

## Möglichkeiten

1. **Phase `woche` von `konferenz_beginn` bis `konferenz_ende`:** nutzt vorhandene Daten, kein neues Feld.
2. **Zusätzlich eine Phase für die Einreichungszeit** (`cfp_ende`): überschneidet sich mit `vor`, Blöcke müssten zwei Phasen gleichzeitig kennen.
3. **Nichts ändern:** die Konferenzwoche bleibt Verkaufsphase.

## Entscheidung

Möglichkeit 1. Es gibt vier Phasen, umgeschaltet im Browser wie bisher:

| Phase | Zeitraum |
|---|---|
| `vor` | bis zum Tag vor `shop_start` |
| `shop` | ab `shop_start` bis zum Tag vor `konferenz_beginn` |
| `woche` | `konferenz_beginn` bis `konferenz_ende` |
| `nach` | nach `konferenz_ende` |

- Ein Block kann für mehrere Phasen gelten: `{{% phase "shop" "woche" %}} … {{% /phase %}}`. Ein unbekannter Name bricht den Bau mit einer Erklärung ab.
- Der Ticketshop bleibt in der Konferenzwoche sichtbar (`shop` und `woche`), wie bisher.
- In der Konferenzwoche zeigt die Seitenleiste „Die Konferenz läuft“ mit Knopf zum Fahrplan, die Startseite statt „Dabei sein“ den Abschnitt „Während der Konferenz“ (Fahrplan, Standort, Rahmenprogramm oder FAQ).
- Eine Einreichungsphase gibt es nicht; die Termine des Call for Papers stehen als Fristen in `data/konferenz.yaml` ([0024](0024-fristen-als-daten.md)).

## Folgen

- Zum Testen: `?phase=woche` an die Adresse hängen.
- Wer einen Block nur in `shop` setzt, sieht ihn in der Konferenzwoche nicht mehr; für „ab Verkauf bis Konferenzende“ `"shop" "woche"` schreiben.
- Umsetzung: `layouts/_default/baseof.html`, `layouts/partials/kopf.html`, `layouts/shortcodes/phase.html`, CSS `.nur-phase` in `assets/css/site.css`.
- Ergänzt [0006](0006-zeitabhaengiges-im-browser.md), das weiter gilt.
