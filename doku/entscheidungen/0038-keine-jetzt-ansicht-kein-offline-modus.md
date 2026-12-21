# 0038: Keine eigene Jetzt-Ansicht und kein Offline-Modus

- **Status:** angenommen
- **Datum:** 2026-12-18, nachgetragen am 2026-12-19
- **Entschieden von:** Orgateam

## Kontext

Das UX-Review vom 2026-12-18 (Punkt T7, Bericht im Git-Verlauf) hat geprüft, ob die Website in der Konferenzwoche eine eigene Ansicht „Jetzt / gleich“ und einen Offline-Modus (Service Worker) bekommen soll. `data/fahrplan.json` wird nur mit `make fahrplan` erneuert, und gebaut wird nur von Hand ([0015](0015-veroeffentlichen-von-hand.md)). Die Seiten sind klein (HTML 8–38 KB, CSS 15 KB).

## Möglichkeiten

1. **Eigene Jetzt-Ansicht aus `fahrplan.json`:** bequem, aber bei kurzfristigen Programmänderungen falsch, bis jemand neu baut.
2. **Offline-Modus per Service Worker:** schneller bei schlechtem WLAN, kann aber alte Stände festhalten.
3. **Verzichten** und deutlich auf pretalx und die Apps verweisen, die den Fahrplan aktuell halten.

## Entscheidung

Möglichkeit 3: keine eigene Jetzt-Ansicht, kein Offline-Modus. Für den aktuellen Fahrplan wird auf pretalx und die Apps verwiesen.

## Folgen

- Der Punkt ist in `doku/redesign.md` (abgeschlossen, im Git-Verlauf) als entschieden vermerkt.
- Eine grobe Programm-Übersicht ohne Uhrzeiten (offener Punkt in `doku/redesign.md`, abgeschlossen, im Git-Verlauf) ist davon nicht berührt.
- Nachteil: Wer die Website in der Konferenzwoche öffnet, braucht für „Was läuft gerade?“ ein zweites Angebot.
