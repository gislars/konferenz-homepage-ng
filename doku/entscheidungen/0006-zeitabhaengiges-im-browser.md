# 0006: Zeitabhängige Teile im Browser umschalten

- **Status:** angenommen, ergänzt durch [0021](0021-folgen-aus-dem-layout-review.md) (Phase schon beim Bau), [0023](0023-phase-konferenzwoche.md) (Phase `woche`), [0056](0056-call-for-participation-als-zustand.md) (Zustand Call for Participation) und [0060](0060-hinweise-nach-phase.md) (Hinweise nach Phase), teilweise abgelöst durch [0046](0046-testparameter-nur-lokal-und-in-der-beta.md) (Punkt: Testparameter)
- **Datum:** vor 2026-12-18, nachgetragen am 2026-12-18

## Kontext

Manche Texte gelten nur vor dem Ticketverkauf, während des Verkaufs oder nach der Konferenz; Hinweise in der Seitenleiste nur für einen Zeitraum. Eine statische Seite ([0002](0002-statische-website-mit-hugo.md)) ändert sich erst beim nächsten Bau, und einen automatischen Bau gibt es nicht.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung, siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

- Seiten kennen drei **Phasen**: `vor`, `shop`, `nach`. Der Browser entscheidet anhand von `shop_start` und `konferenz_ende` aus `data/konferenz.yaml`, ohne Neubau. Im Text: `{{% phase "shop" %}} … {{% /phase %}}`.
- **Hinweiskästen** in `data/hinweise.yaml` haben `ab`/`bis`.
- Zum Testen lässt sich die Phase an die Adresse hängen: `?phase=vor`, `?phase=shop`, `?phase=nach`.

## Folgen

- Alle Phasen stehen im HTML; ausgeblendete Teile sind im Quelltext sichtbar. Für vertrauliche Inhalte ist das kein Versteck.
- Ganze Seiten und Bereiche erscheinen dagegen nicht nach Datum, sondern werden von Hand freigeschaltet: [0015](0015-veroeffentlichen-von-hand.md).
