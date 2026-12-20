# 0054: Der Menüknopf auf dem Handy zeigt drei Striche ohne sichtbare Beschriftung

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** löst [0029](0029-handy-kopfzeile-und-menue.md) teilweise ab (Punkte: Beschriftung „Menü“, Attribut `hidden` am Knopf)

## Kontext

[0029](0029-handy-kopfzeile-und-menue.md) sah einen Knopf mit der Beschriftung „Menü“ vor. In der schmalen, mitlaufenden Kopfzeile ([0031](0031-mitlaufende-kopfzeile-auf-dem-handy.md)) konkurriert die Beschriftung mit Name und Datum um den Platz. Das Symbol mit drei Strichen ist auf Handys weit verbreitet. Für Screenreader muss der Knopf weiter einen Namen haben.

## Möglichkeiten

1. **Beschriftung „Menü“ wie bisher:** eindeutig, braucht aber Platz und drängt Name und Datum zusammen.
2. **Symbol und sichtbare Beschriftung:** am eindeutigsten, braucht am meisten Platz.
3. **Nur Symbol, Name für Screenreader:** spart Platz, bekanntes Muster.

## Entscheidung

Möglichkeit 3. Der Knopf zeigt drei Striche, geöffnet ein Kreuz. Der Name „Menü“ steht für Screenreader im Knopf, sichtbar ist er nicht. Die Tippfläche bleibt so groß, wie WCAG für Tippziele empfiehlt (Wert im Code). Ein Tipp auf einen Link im Menü schließt es.

## Folgen

- Code: `layouts/partials/leiste.html`, `assets/css/site.css`; `make pruefen` misst die Tippfläche (Regel `tippziel`) und ob der Knopf sichtbar ist (Regel `handy`).
- Der Knopf wird nicht mehr über das Attribut `hidden` versteckt (so in 0029), sondern per CSS nur auf dem Handy mit JavaScript gezeigt, weil `hidden` jetzt überall Vorrang vor anderen Regeln hat.
- Nachteil: Wer das Symbol nicht kennt, muss es ausprobieren.
