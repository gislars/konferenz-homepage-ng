# 0044: Jede Angabe wird nur an einer Stelle gepflegt, anzeigen darf man sie mehrfach

- **Status:** angenommen, ergänzt durch [0045](0045-website-fuehrt-beim-cfp.md), [0048](0048-kalender-abo-fuer-das-rahmenprogramm.md) und [0061](0061-bildungszeit-als-daten.md)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** löst [0004](0004-eckdaten-nur-an-einer-stelle.md) teilweise ab (Punkt: Ausnahme für Reisekostenbeihilfe und Konferenzsprache) und erweitert es auf alle Angaben

## Kontext

[0004](0004-eckdaten-nur-an-einer-stelle.md) regelt Eckdaten, Preise, Links und Menü. Im Redesign zeigte sich, dass auch andere Angaben doppelt gepflegt wurden und auseinanderliefen: E-Mail-Adressen im Text, die Regel zum Gutscheincode für Beitragende auf Call for Participation und Anmeldung, Formate mit Dauer in Tabelle und Aufklapptexten, Fristen in mehreren Texten. Für das Orgateam ist jede doppelte Stelle eine Fehlerquelle. 0004 hatte Reisekostenbeihilfe und Konferenzsprache ausdrücklich doppelt erlaubt, mit dem Hinweis, beide Stellen nachzuziehen.

## Möglichkeiten

1. **Jede Angabe nur an einer Seite zeigen:** keine doppelte Pflege, aber Besuchende müssten Informationen zusammensuchen.
2. **Doppelt zeigen und doppelt pflegen:** bequem für Besuchende, aber Texte laufen auseinander.
3. **Einmal pflegen, mehrfach zeigen:** die Angabe steht an einer Stelle und wird per Shortcode oder Textbaustein überall eingesetzt, wo sie hilft.

## Entscheidung

Möglichkeit 3. Jede Angabe wird an genau einer Stelle gepflegt. Erscheinen darf sie auf mehreren Seiten, wenn das den Besuchenden hilft. Nicht erlaubt ist, denselben Inhalt an zwei Stellen von Hand zu pflegen. Die Ausnahme aus 0004 entfällt: Die Konferenzsprache steht in `data/konferenz.yaml` (`sprache`), die Reisekostenbeihilfe als Textbaustein.

## Folgen

- Werkzeuge: `{{% wert %}}` und `{{% frist %}}` (Daten in `data/konferenz.yaml`), `{{< mail an="…" >}}` (Adressen unter `kontakt:`), `data/formate.yaml` mit Shortcode `formate`, Textbausteine in `content/bausteine/` mit `{{% baustein "name" %}}`, Termine aus `data/rahmenprogramm.yaml`.
- `make pruefen` meldet E-Mail-Adressen aus `kontakt:`, die fest im Text stehen, als Fehler (auch in AGB und Datenschutz) und feste Daten im Text, die einer Frist entsprechen, als Warnung.
- Nachteil: Neue Mitglieder im Orgateam müssen die Shortcodes kennen; sie stehen in `doku/REFERENZ.md`.
- Ergänzt durch [0045](0045-website-fuehrt-beim-cfp.md) (Text des Call for Participation) und [0048](0048-kalender-abo-fuer-das-rahmenprogramm.md) (Kalenderdatei aus denselben Terminen).
