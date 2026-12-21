# 0024: Fristen als Daten in konferenz.yaml

- **Status:** angenommen, ergänzt durch [0037](0037-stornofrist-berechnet.md) (`storno_ende`) und [0056](0056-call-for-participation-als-zustand.md) (Zustand Call for Participation)
- **Datum:** 2026-12-18

## Kontext

Mindestens 16 Stellen nannten Termine fest im Text, acht davon im Call for Papers (UX-Review, Befund D1). Dieselbe Frist stand teils an mehreren Stellen und widersprach sich dann (Community-Voting). Das verletzt „Eckdaten nur an einer Stelle“ ([0004](0004-eckdaten-nur-an-einer-stelle.md)). Vorgabe des Orgateams: Es darf für das Orgateam nicht kompliziert werden; Änderungen müssen schnell gehen.

## Möglichkeiten

1. **Einfache Liste `fristen:` aus Name und Datum**, im Text per Shortcode `{{% frist "name" %}}`. Der Text drumherum bleibt normales Markdown.
2. **Fristen mit Beschreibung und Zeitraum** (`text`, `von`, `bis`), daraus erzeugte Terminliste. Mächtiger, aber jeder Eintrag hat mehrere Felder, und Texte wandern aus dem Markdown in die YAML-Datei.
3. **Daten weiter im Text**, nur eine Prüfregel.

## Entscheidung

Möglichkeit 1.

- In `data/konferenz.yaml` steht unter `fristen:` je Zeile ein Name und ein Datum: `cfp_ende: "2026-11-01"`. Steht nur der Monat fest: `programm: "2027-01"`.
- Im Text: `{{% frist "cfp_ende" %}}` ergibt „1. November 2026“, ein Monat ergibt „Januar 2027“. „ab“ oder „bis“ stehen im Text davor. `{{% frist "name" "am" %}}` ergibt „am 4. März 2027“ oder, solange nur der Monat feststeht, „im März 2027“.
- Zu Beginn der Planung steht oft nur der Monat fest, der Tag folgt später. Texte werden deshalb so geschrieben, dass sie für beides passen; „Anfang“ oder „Ende“ vor einer Frist vermeiden.
- Auch `shop_start` darf zunächst nur der Monat sein. Dann bleibt die Phase `vor` ([0023](0023-phase-konferenzwoche.md)), bis der Tag eingetragen ist; `make pruefen` warnt, wenn der Monat begonnen hat und der Tag fehlt.
- `frist` kennt außerdem `shop_start`, `konferenz_beginn` und `konferenz_ende`, damit alle Termine im Fließtext gleich aussehen.
- Ein unbekannter Name bricht den Bau mit einer Erklärung ab.
- `make pruefen` (Regel `fristen`) meldet ein falsches Datumsformat als Fehler, ein Datum einer Frist, das noch fest im Text steht, als Warnung, und als Hinweis ungenutzte Fristen und übrige feste Daten im Text. Zeilen, die mit „Stand“ beginnen (z. B. „Stand der AGB“), sind ausgenommen.
- Termine einzelner Veranstaltungen im Rahmenprogramm bleiben in `data/rahmenprogramm.yaml`.

## Folgen

- Eine Frist ändern: eine Zeile in `data/konferenz.yaml`. Neue Frist: Zeile ergänzen und im Text verwenden.
- Beim Jahreswechsel geht man die Liste `fristen:` mit durch (`doku/betrieb.md`, „Neuer Jahrgang“).
- Eine Phase für die Einreichungszeit oder Hinweise nach Fristen sind damit später möglich, aber nicht Teil dieser Entscheidung.
- Umsetzung: `layouts/shortcodes/frist.html`, Schema in `werkzeug/konferenz.schema.json`, Regel in `werkzeug/pruefung/konferenz.py`.
