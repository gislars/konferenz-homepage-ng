# 0036: Kein Ticketknopf in der Kopfzeile auf dem Handy

- **Status:** angenommen
- **Datum:** 2026-12-19
- **Entschieden von:** Orgateam
- **Ergänzt / löst ab:** ergänzt [0029](0029-handy-kopfzeile-und-menue.md)

Diese Entscheidung stand zuerst als „Nachtrag 2026-12-19“ in 0029 und wurde nach [0035](0035-regeln-fuer-entscheidungen.md) unverändert in eine eigene Datei verschoben.

## Kontext

Offen war, ob der Ticketknopf in den Phasen `shop` und `woche` zusätzlich klein in die Kopfzeile auf dem Handy ([0029](0029-handy-kopfzeile-und-menue.md)) kommt.

## Möglichkeiten

1. **Zweiter Knopf „Tickets“ neben „Menü“** in `shop` und `woche`.
2. **Kein Knopf in der Kopfzeile;** Ticketstatus nach dem Inhalt und „Anmeldung“ im Menü.

## Entscheidung

Möglichkeit 2: **kein Ticketknopf in der Kopfzeile**, auch nicht im Verkauf und in der Konferenzwoche.

Die Kopfzeile trägt schon Name, Ort, Datum und „Menü“; bei 320 px ist kein Platz für einen zweiten Knopf in voller Tippgröße. Ohne mitlaufenden Kopf wäre er nur am Seitenanfang zu sehen, wo auf der Startseite schon der Ticketstatus steht und auf Unterseiten der Inhalt beginnen soll. Zwei Knöpfe nebeneinander würden mit „Menü“ konkurrieren. Der Ticketstatus steht auf jeder Unterseite nach dem Inhalt, „Anmeldung“ im Menü. Begründung und Vergleich mit anderen Hugo-Themes: [Recherche vom 2026-12-19](../reviews/2026-12-19-hugo-vorlagen-mobil.md), Abschnitt 4.

## Folgen

- Soll es später doch einen geben, dann als Textlink „Tickets“, nur in `shop` und `woche` und erst ab etwa 360 px Breite, festgehalten als neue Entscheidung.
- Nachteil: Wer auf einer Unterseite ein Ticket sucht, muss bis nach dem Inhalt scrollen oder das Menü öffnen.
