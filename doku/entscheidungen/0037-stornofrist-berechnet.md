# 0037: Stornofrist wird berechnet und ist als Frist nutzbar

- **Status:** angenommen
- **Datum:** vor 2026-12-19, nachgetragen am 2026-12-19
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0024](0024-fristen-als-daten.md)

## Kontext

Bis wann ein Ticket kostenlos storniert werden kann, hängt am Konferenzbeginn: eine feste Zahl von Tagen davor (`storno_tage` in `data/konferenz.yaml`). [0024](0024-fristen-als-daten.md) nennt als Namen für `{{% frist %}}` außer den Einträgen unter `fristen:` nur `shop_start`, `konferenz_beginn` und `konferenz_ende`. Der Shortcode kannte aber schon `storno_ende`.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung). Naheliegende Alternative wäre ein eigener Eintrag `storno_ende` unter `fristen:`; der müsste bei jeder Verschiebung der Konferenz von Hand nachgezogen werden ([0004](0004-eckdaten-nur-an-einer-stelle.md)).

## Entscheidung

- `storno_ende` wird aus `konferenz_beginn` minus `storno_tage` berechnet und nicht von Hand gepflegt.
- `{{% frist "storno_ende" %}}` ist wie die übrigen Fristen im Text nutzbar.

## Folgen

- Umsetzung: `layouts/partials/frist-text.html`, `layouts/shortcodes/frist.html`.
- Stornobedingungen ändern: nur `storno_tage` anpassen.
