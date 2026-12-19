# 0015: Veröffentlichen von Hand, ohne Zeitsteuerung

- **Status:** angenommen, ergänzt durch [0023](0023-phase-konferenzwoche.md) (vierte Phase `woche`)
- **Datum:** 2026-12-18

## Kontext

Bereiche der Website werden schrittweise freigeschaltet ([0014](0014-schrittweise-freischalten.md)). Zu klären war, ob das zeitgesteuert geschehen soll (Seiten ab oder bis zu einem Datum) und wann gebaut und veröffentlicht wird.

## Möglichkeiten

1. **Im Browser nach Datum umschalten** (`sichtbar_ab` / `sichtbar_bis`): kein Bau nötig, aber Inhalte stehen vorab im HTML.
2. **Beim Bau nach Datum** (`publishDate` / `expiryDate`): verlangt einen zeitgesteuerten Bau. Täglich zu bauen wäre über das Jahr fast immer ohne Anlass; geplante Läufe auf GitHub starten zudem verspätet und werden in ruhigen Zeiten abgeschaltet.
3. **Von Hand:** Die Orga entscheidet, wann ein Bereich fertig ist, schaltet ihn frei, baut und veröffentlicht.

## Entscheidung

Möglichkeit 3.

- Gebaut und veröffentlicht wird, **wenn sich etwas geändert hat**. Es gibt keine zeitgesteuerte Veröffentlichung.
- Wann ein Bereich (z. B. das Rahmenprogramm) fertig ist und veröffentlicht wird, entscheidet das Orgateam; es baut und veröffentlicht dann selbst.
- Was nicht erscheinen soll, ist ein Entwurf: Hugo nimmt nichts mit `draft: true` mit.
  - eine einzelne Seite: `draft: true`
  - ein ganzer Bereich mit Unterseiten: im `_index.md` des Bereichs `cascade:` und darunter `draft: true`. Menüpunkt, Unterseiten und Links aus den Vorlagen (z. B. bei den Extras) verschwinden dann von selbst.
- Seiten haben **keine Start- und Enddaten**.

## Folgen

- `hugo.toml` setzt `buildFuture` und `buildExpired`, damit Datumsangaben im Seitenkopf nie unbemerkt eine Seite ausblenden; `buildDrafts` bleibt aus.
- `make pruefen` (Regel `freischalten`) meldet Datumsfelder wie `publishDate` als wirkungslos, `draft: true` auf einer Bereichsseite ohne `cascade` (Unterseiten würden verwaisen), listet nicht veröffentlichte Bereiche als Hinweis und meldet Links ohne Ziel.
- Links im Text auf einen nicht veröffentlichten Bereich meldet `make pruefen` als fehlendes Ziel; solche Stellen gehören dann in einen Entwurf.
- Zeitabhängige **Textteile** (Phasen `vor` / `shop` / `nach`) und Hinweiskästen mit `ab` / `bis` bleiben, weil sie ohne Bau im Browser umschalten ([0006](0006-zeitabhaengiges-im-browser.md)).
