# 0014: Menüpunkte und Seiten werden schrittweise nach Planungsstand freigeschaltet

- **Status:** angenommen, ergänzt durch [0057](0057-unterseiten-ohne-hugo-menues.md) (Unterseiten aus dem Feld `nav`) und [0063](0063-sponsorenangaben-global-schalten.md) (Angaben der Sponsoren)
- **Datum:** 2026-12-18

## Kontext

Zu Beginn der Planung einer Konferenz stehen noch nicht alle Angaben fest. Menüpunkte und Unterseiten werden deshalb erst aktiviert, wenn ihr Inhalt verlässlich ist. Das betrifft viele Bereiche, zum Beispiel das Rahmenprogramm, die Exkursionen oder die Apps-Seite.

## Möglichkeiten

Nicht festgehalten (siehe [0035](0035-regeln-fuer-entscheidungen.md)).

## Entscheidung

- Die Website wird **schrittweise je nach Planungsstand** veröffentlicht. Ein Menüpunkt und seine Seiten erscheinen erst, wenn die Orga sie freigibt.
- Das gilt für **alle Menüpunkte und Unterseiten**, auch künftig. Das Rahmenprogramm ist nur ein Beispiel: Es wird später hinzugeschaltet, sobald die Termine feststehen.
- Ob und wann ein Bereich freigeschaltet wird, entscheidet die Orga von Hand. Wie freigeschaltet und veröffentlicht wird, regelt [0015](0015-veroeffentlichen-von-hand.md).

## Folgen

- Welche Menüpunkte und Seiten in der Hugo-Fassung 2027 sichtbar sind, ist Test- und Aufbaustand, keine Festlegung.
- Ein Bereich wird mit einem Schalter zu- und abgeschaltet: `cascade:` mit `draft: true` im `_index.md` des Bereichs ([0015](0015-veroeffentlichen-von-hand.md)). Der Menüeintrag in `data/konferenz.yaml` bleibt stehen und erscheint erst, wenn der Bereich veröffentlicht ist.
