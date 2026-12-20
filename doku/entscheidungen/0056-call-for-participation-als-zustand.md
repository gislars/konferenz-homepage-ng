# 0056: Der Call for Participation ist ein eigener Zustand neben den Phasen

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0006](0006-zeitabhaengiges-im-browser.md) (Umschalten im Browser), [0023](0023-phase-konferenzwoche.md) (vier Phasen) und [0024](0024-fristen-als-daten.md) (Fristen als Daten)

## Kontext

Die Website kennt vier Phasen (`vor`, `shop`, `woche`, `nach`; [0006](0006-zeitabhaengiges-im-browser.md), [0023](0023-phase-konferenzwoche.md)). Der Call for Participation liegt quer dazu: Er beginnt meist vor dem Ticketverkauf und kann in den Verkauf hineinreichen. Während der Einreichung sollen Startseite, Ticketstatus und Menü auf das Einreichen hinweisen, danach nicht mehr. Die Fristen stehen schon als Daten in `data/konferenz.yaml` ([0024](0024-fristen-als-daten.md)).

## Möglichkeiten

1. **Fünfte Phase „cfp“:** passt nicht, weil Einreichung und Ticketverkauf sich überschneiden können.
2. **Hinweise von Hand ein- und ausschalten:** zwei zusätzliche Arbeitsschritte im Jahr, die man leicht vergisst.
3. **Eigener Zustand „offen“/„zu“ aus den Fristen `cfp_start` und `cfp_ende`,** unabhängig von der Phase, im Browser nachgerechnet wie die Phasen.

## Entscheidung

Möglichkeit 3. Der Call for Participation ist „offen“ von `fristen.cfp_start` bis einschließlich `fristen.cfp_ende`, sonst „zu“. Der Zustand wird beim Bau gesetzt und im Browser mit dem heutigen Tag nachgerechnet, wie die Phasen. Steht für eine der Fristen nur der Monat fest, ist er „zu“. Was nur während der Einreichung erscheint, trägt die Klasse `nur-cfp`.

## Folgen

- Code: `layouts/_default/baseof.html` (`data-cfp` beim Bau), `layouts/partials/kopf.html` (Nachrechnen im Browser), `assets/css/site.css` (`nur-cfp`).
- Gesteuert werden der Menüpunkt ([0043](0043-cfp-als-menuepunkt-waehrend-der-einreichung.md)), der Weg „Vortragen“ auf der Startseite (`layouts/partials/wege.html`) und der Knopf „Vortrag einreichen“ im Ticketstatus (`layouts/partials/status.html`).
- `make pruefen` warnt, wenn `cfp_start` oder `cfp_ende` nur den Monat nennt (Regel `fristen`).
- Zum Ansehen des anderen Zustands gibt es `?cfp=offen` und `?cfp=zu`, nur lokal und in der Beta ([0046](0046-testparameter-nur-lokal-und-in-der-beta.md)).
