# 0051: Schriftgrößen in rem mit festem Verhältnis zwischen den Stufen

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam

## Kontext

Schriftgrößen standen in Pixeln. Eine im Browser eingestellte größere Grundschrift wirkte dadurch nicht, was für sehbehinderte Menschen ein Hindernis ist (WCAG 1.4.4). Die Stufen der Schriftskala lagen teils so nah beieinander, dass Überschriften verschiedener Ebenen kaum zu unterscheiden waren. Ein Entwurf mit eigener Skala für das Handy (reservierte Nummer 0032) wurde verworfen, weil zwei Skalen doppelte Pflege bedeuten.

## Möglichkeiten

1. **Pixel behalten:** einfach, aber die Grundschrift des Browsers wirkt nicht.
2. **rem mit freien Werten je Stufe:** wächst mit, aber die Abstände zwischen den Stufen bleiben zufällig.
3. **rem mit festem Verhältnis** zwischen den Stufen ab dem Fließtext, eine Skala für alle Geräte.
4. **Eigene Skala für das Handy:** verworfen (0032).

## Entscheidung

Möglichkeit 3. Alle Schriftgrößen stehen in `rem` in der Skala `--text-*`; ab dem Fließtext folgen die Stufen einem festen Verhältnis, Überschriften verschiedener Ebenen sind klar unterscheidbar. Es gibt eine Skala mit denselben Variablen für alle Geräte; einzelne Werte dürfen auf dem Handy kleiner sein (z. B. der Seitentitel), eine zweite Skala gibt es nicht. Die Werte stehen im Code, nicht hier ([0035](0035-regeln-fuer-entscheidungen.md)).

## Folgen

- Skala und Rollen stehen am Anfang von `assets/css/site.css`; die Regel `gestaltung` in `make pruefen` lässt nur diese Variablen zu.
- Zusammen mit den Umbruchpunkten in `em` ([0052](0052-umbruchpunkte-in-em.md)) bleibt die Seite bei großer Grundschrift lesbar.
