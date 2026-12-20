# 0052: Umbruchpunkte des Layouts in em statt Pixeln

- **Status:** vorgeschlagen (Branch `redesign`, im Code umgesetzt; wird beim Merge nach `main` angenommen)
- **Datum:** 2026-12-20
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0029](0029-handy-kopfzeile-und-menue.md) (Umbruchpunkte der Handy-Ansicht) und [0051](0051-schriftgroessen-in-rem.md)

## Kontext

Die Umbruchpunkte zwischen Desktop- und Handy-Ansicht standen in Pixeln. Mit größerer Grundschrift im Browser ([0051](0051-schriftgroessen-in-rem.md)) blieb die breite Ansicht mit Seitenleiste und Spalten bestehen, während die Schrift wuchs; Wörter wurden zerrissen, der Name in der Kopfzeile brach mehrfach um.

## Möglichkeiten

1. **Pixel behalten:** Layout ignoriert die Grundschrift.
2. **Umbruchpunkte in `em`:** bei größerer Grundschrift kommt die schmale Ansicht früher, die Schrift behält Platz.
3. **Container Queries je Baustein:** feiner, aber aufwendiger und für die wenigen Umbrüche nicht nötig.

## Entscheidung

Möglichkeit 2. Alle `@media`-Umbruchpunkte stehen in `em`, umgerechnet von den bisherigen Pixelwerten bei normaler Schrift. Bei normaler Schrift ändert sich nichts.

## Folgen

- Code: `assets/css/site.css`. Die Werte in älteren Entscheidungen ([0029](0029-handy-kopfzeile-und-menue.md): 900 px, 500 px) beschreiben den Stand bei normaler Schrift.
- `make pruefen` misst die Handy-Ansicht weiter in festen Bildschirmgrößen.
