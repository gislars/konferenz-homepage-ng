# 0041: Jede Seite ist ohne JavaScript nutzbar

- **Status:** angenommen
- **Datum:** vor 2026-12-19, nachgetragen am 2026-12-19
- **Entschieden von:** Orgateam

## Kontext

Mehrere Entscheidungen setzen stillschweigend denselben Grundsatz um: Die Phase steht schon beim Bau fest und das Script korrigiert nur ([0021](0021-folgen-aus-dem-layout-review.md)), das Menü auf dem Handy ist ohne JavaScript offen und der Knopf erst mit JavaScript sichtbar ([0029](0029-handy-kopfzeile-und-menue.md)). Festgehalten war der Grundsatz bisher nirgends.

## Möglichkeiten

Nicht festgehalten (nachgetragene Entscheidung).

## Entscheidung

Inhalte und Navigation funktionieren ohne JavaScript. JavaScript verbessert nur (Umschalten nach Phase im Browser, Menüknopf, Suche in FAQ und Helfen). Bedienelemente, die JavaScript brauchen, sollen erst erscheinen, wenn es läuft.

Ausnahme: fremde Widgets wie das pretalx-Fahrplan-Widget ([0013](0013-pretalx-widget-unveraendert.md)) und das pretix-Ticketwidget; neben ihnen steht ein normaler Link zum Angebot (Programmseite: „Fahrplan bei pretalx“, Ticketshop: Hinweis in `<noscript>`).

## Folgen

- Neue Bausteine werden zuerst ohne JavaScript gebaut.
- Noch nicht überall umgesetzt: Das Suchfeld auf FAQ und Helfen ist auch ohne JavaScript sichtbar; das Einblenden erst mit JavaScript ist in `doku/redesign.md` (abgeschlossen, im Git-Verlauf) vorgemerkt (T5).
- Nachteil: Manche Komfortfunktionen gibt es nicht oder nur doppelt (HTML-Fassung plus Verbesserung).
